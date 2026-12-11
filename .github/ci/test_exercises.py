"""Confere se cada check.py aceita a solução certa e recusa a errada. Contém gabaritos."""
import json, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "exercises"
failed = []

def run(cwd, *cmd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=60).returncode

def expect(name, code, ok):
    passed = (code == 0) == ok
    print(f"{'ok ' if passed else 'ERRO'} {name}")
    if not passed:
        failed.append(name)

def git(*args):
    subprocess.run(["git", "-c", "user.name=ci", "-c", "user.email=ci@example.invalid", "-c", "commit.gpgsign=false", *args],
                   cwd=ROOT / "git-revert" / "work", check=True, capture_output=True)

py = sys.executable

for meta in ROOT.glob("*/exercise.json"):
    data = json.loads(meta.read_text(encoding="utf-8"))
    if data["id"] != meta.parent.name or not (meta.parent / data["check"]).is_file():
        failed.append(f"metadados de {meta.parent.name}")

d = ROOT / "git-revert"
subprocess.run([py, "setup.py"], cwd=d, check=True, capture_output=True)
expect("git-revert sem solução", run(d, py, "check.py"), False)
git("reset", "-q", "--hard", "HEAD~1")
expect("git-revert reescrevendo histórico", run(d, py, "check.py"), False)
git("reset", "-q", "--hard", "enviado")
git("revert", "--no-edit", "HEAD")
expect("git-revert com revert", run(d, py, "check.py"), True)

d = ROOT / "log-triage"
expect("log-triage certa", run(d, py, "check.py", "/api/orders"), True)
expect("log-triage errada", run(d, py, "check.py", "/login"), False)

SOLUTION = """import sys, urllib.request, urllib.error
try:
    with urllib.request.urlopen(sys.argv[1], timeout=2) as r: sys.exit(0 if r.status == 200 else 1)
except urllib.error.HTTPError: sys.exit(1)
except OSError: sys.exit(2)
"""
d = ROOT / "healthcheck"
expect("healthcheck esqueleto", run(d, py, "check.py"), False)
with tempfile.TemporaryDirectory() as tmp:
    solution = Path(tmp) / "solution.py"
    solution.write_text(SOLUTION)
    expect("healthcheck com solução", run(d, py, "check.py", str(solution)), True)

missing = {p.parent.name for p in ROOT.glob("*/exercise.json")} - {"git-revert", "log-triage", "healthcheck"}
failed.extend(f"{name}: sem teste no CI" for name in missing)
print("\n".join(failed) or "OK")
sys.exit(bool(failed))
