import subprocess, sys
from pathlib import Path
w = Path(__file__).parent / "work"
if w.exists(): sys.exit("work/ ja existe; apague antes")
w.mkdir()
def git(*a): subprocess.run(["git","-c","user.name=lab","-c","user.email=lab@example.invalid","-c","commit.gpgsign=false",*a], cwd=w, check=True, capture_output=True)
git("init", "-q")
for text, msg in [("port=8080\n","config inicial"), ("port=80800\n","ajusta porta")]:
    (w / "config.txt").write_text(text); git("add","config.txt"); git("commit","-qm",msg)
git("tag", "enviado")
print("criado em", w)
