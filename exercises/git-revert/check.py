import subprocess, sys
from pathlib import Path
w = Path(__file__).parent / "work"
def git(*a): return subprocess.run(["git",*a], cwd=w, capture_output=True, text=True)
if not w.exists(): sys.exit("rode setup.py antes")
if git("merge-base","--is-ancestor","enviado","HEAD").returncode: sys.exit("falhou: o historico enviado foi reescrito")
if git("show","HEAD:config.txt").stdout.strip() != "port=8080": sys.exit("falhou: config.txt no ultimo commit ainda esta errado")
print("OK")
