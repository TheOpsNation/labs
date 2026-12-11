import sys
from collections import Counter
from pathlib import Path
rows = (l.split() for l in (Path(__file__).parent / "access.log").read_text().splitlines())
answer = Counter(r[2] for r in rows if r[3].startswith("5")).most_common(1)[0][0]
if len(sys.argv) != 2: sys.exit("uso: python check.py /rota")
# Git Bash converte "/api/x" em caminho do Windows; compare o final
ok = sys.argv[1].replace("\\", "/").rstrip("/").endswith(answer)
print("OK" if ok else "falhou: conte os status 5xx por rota")
sys.exit(0 if ok else 1)
