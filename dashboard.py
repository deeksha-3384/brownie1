from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess,json,sys,webbrowser
from collections import Counter
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'scripts'))
from classify_commit import classify

def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf-8',errors='replace').strip()
class Handler(BaseHTTPRequestHandler):
    def send(self,data,kind='application/json',status=200):
        self.send_response(status); self.send_header('Content-Type',kind+'; charset=utf-8'); self.end_headers(); self.wfile.write(data.encode('utf-8'))
    def do_GET(self):
        if self.path=='/': self.send((ROOT/'dashboard.html').read_text(encoding='utf-8'),'text/html'); return
        if self.path=='/api/data':
            try:
                commits=[dict(hash=h,message=m) for h,m in (line.split('\t',1) for line in git('log','-100','--pretty=format:%h%x09%s').splitlines())]
                self.send(json.dumps(dict(commits=commits,counts=Counter(c['message'].split(':')[0] for c in commits),files=len(git('ls-files').splitlines()),branch=git('branch','--show-current'),readme=(ROOT/'README.md').read_text(encoding='utf-8'),staged=git('diff','--cached','--name-only').splitlines())))
            except Exception as e: self.send(json.dumps({'error':str(e)}),status=500)
            return
        self.send('{}',status=404)
    def do_POST(self):
        if self.path!='/api/classify': self.send('{}',status=404); return
        try:
            n=int(self.headers.get('Content-Length','0'))
            if n>100000: self.send('{}',status=413); return
            d=json.loads(self.rfile.read(n)); self.send(json.dumps({'prefix':classify(str(d.get('files','')),str(d.get('changes','')))}))
        except Exception as e: self.send(json.dumps({'error':str(e)}),status=400)
if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',8765),Handler)
    print('WhackFlow: http://127.0.0.1:8765',flush=True)
    webbrowser.open('http://127.0.0.1:8765')
    server.serve_forever()
