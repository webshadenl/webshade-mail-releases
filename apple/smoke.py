"""Check the real app without leaking profile names, local URLs or tokens."""
from pathlib import Path
import subprocess, sys
exe = str(Path(sys.argv[1]).resolve())
with subprocess.Popen([exe,"--verify-webshade"],stdout=subprocess.PIPE,text=True) as process:
    try:
        log, _ = process.communicate(timeout=100)
    except subprocess.TimeoutExpired:
        process.kill()
        raise RuntimeError("De app heeft het startscherm niet tijdig bevestigd.")
    print(log)
    if process.returncode or "Webshade Mail WKWebView ready" not in log:
        raise RuntimeError("Het startscherm van Webshade Mail ontbreekt.")
