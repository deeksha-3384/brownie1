import subprocess
import re
import sys

RULES = {
    "whack": r"feature|implement|new endpoint|new function",
    "unbreak": r"fix|bug|error|exception|incorrect",
    "polish": r"css|style|button|layout|theme|color|font",
    "brainwave": r"model|predict|tensorflow|torch|gemini|llm|embedding",
    "experiment": r"prototype|experiment|sandbox|poc",
    "blueprint": r"refactor|architecture|restructure|migration",
    "scribble": r"readme|documentation|docs|\.md\b",
    "tune": r"optimize|cache|performance|latency|benchmark",
    "checkpoint": r"test|assert|pytest|unittest|validation"
}

def classify(files, changes):
    scores = {key: 0 for key in RULES}
    for key, pattern in RULES.items():
        scores[key] += 3 * len(re.findall(pattern, files.lower()))
        scores[key] += len(re.findall(pattern, changes.lower()))
    if not any(scores.values()):
        return "whack"
    return max(scores, key=scores.get)

def main():
    files = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only"],
        text=True, encoding="utf-8", errors="replace"
    )
    diff = subprocess.check_output(
        ["git", "diff", "--cached", "--unified=0"],
        text=True, encoding="utf-8", errors="replace"
    )
    changes = "\n".join(
        line[1:] for line in diff.splitlines()
        if line.startswith("+") and not line.startswith("+++")
    )
    print(classify(files, changes))

if __name__ == "__main__":
    main()
