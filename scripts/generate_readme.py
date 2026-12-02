import subprocess
from pathlib import Path
from collections import Counter

root = Path.cwd()
name = root.name

def git(*args):
    return subprocess.check_output(
        ["git", *args], text=True,
        encoding="utf-8", errors="replace"
    ).strip()

files = git("ls-files").splitlines()

languages = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".html": "HTML",
    ".css": "CSS",
    ".java": "Java",
    ".cpp": "C++",
    ".yml": "GitHub Actions / YAML"
}

stack = sorted({
    languages[Path(f).suffix]
    for f in files if Path(f).suffix in languages
})

try:
    commits = git("log", "-20", "--pretty=format:%s").splitlines()
except subprocess.CalledProcessError:
    commits = []

commits = [
    c for c in commits
    if c != "scribble: Refresh generated README"
][:10]

types = Counter(
    c.split(":")[0] for c in commits if ":" in c
)

lines = [
    f"# {name}",
    "",
    "## Project Overview",
    "",
    "Automated repository management with intelligent commit",
    "classification and personalized documentation.",
    "",
    "## Technology Stack",
    ""
]

lines += [f"- {s}" for s in stack]
lines += ["", "## Repository Statistics", "",
          f"- Tracked files: {len(set(files) | {'README.md'})}",
          "", "## Project Structure", "", "```"]

lines += sorted(set(files) | {"README.md"})
lines += ["```", "", "## Recent Development Activity", ""]

lines += [f"- {c}" for c in commits]
lines += ["", "## Commit Classification Analytics", "",
          "| Commit Type | Count |", "|---|---:|"]

lines += [f"| {k} | {v} |" for k,v in types.items()]

lines += [
    "", "## Getting Started", "", "```bash",
    "git config core.hooksPath hooks",
    "python scripts/generate_readme.py",
    "```", "",
    "## Automation", "",
    "Git hooks classify staged changes automatically.",
    "GitHub Actions refreshes this README on pushes.",
    "",
    "Built for the wHACKiest Brownie Challenge."
]

(root / "README.md").write_text(
    "\n".join(lines) + "\n", encoding="utf-8"
)
print("Personalized README generated successfully!")
