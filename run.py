import subprocess
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"

if not PYTHON.exists():
    input("Khong tim thay .venv. Hay dat run.py trong thu muc du an. Nhan Enter de thoat.")
    raise SystemExit(1)

commands = [
    [str(PYTHON), "-m", "uvicorn", "titiler.application.main:app", "--port", "8000"],
    [str(PYTHON), "-m", "http.server", "8080", "--bind", "127.0.0.1"],
]
servers = [subprocess.Popen(cmd, cwd=ROOT) for cmd in commands]

try:
    time.sleep(5)
    if any(s.poll() is not None for s in servers):
        print("Mot may chu khong chay duoc. Kiem tra cong 8000/8080 co dang bi dung khong.")
    else:
        webbrowser.open("http://127.0.0.1:8080/map.html")
        print("Ban do dang chay.")
    input("Nhan Enter de tat.\n")
except KeyboardInterrupt:
    pass
finally:
    for s in servers:
        s.terminate()
