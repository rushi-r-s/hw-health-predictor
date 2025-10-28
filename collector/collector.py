import time, csv, psutil, subprocess, argparse, datetime as dt

def read_smart(dev="/dev/sda"):
    try:
        out = subprocess.check_output(["smartctl", "-H", dev], text=True, stderr=subprocess.STDOUT)
        ok = 1 if "PASSED" in out else 0
        return {"smart_ok": ok}
    except Exception:
        return {"smart_ok": -1}

def sample(dev="/dev/sda"):
    io = psutil.disk_io_counters()
    return {
        "ts": dt.datetime.utcnow().isoformat(),
        "cpu_pct": psutil.cpu_percent(interval=None),
        "mem_pct": psutil.virtual_memory().percent,
        "disk_read": getattr(io, "read_bytes", 0),
        "disk_write": getattr(io, "write_bytes", 0),
        **read_smart(dev),
    }

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/sample_metrics.csv")
    ap.add_argument("--interval", type=int, default=5)
    ap.add_argument("--duration", type=int, default=60)
    ap.add_argument("--device", default="/dev/sda")
    args = ap.parse_args()

    end = time.time() + args.duration
    with open(args.out, "w", newline="") as f:
        fields = ["ts","cpu_pct","mem_pct","disk_read","disk_write","smart_ok"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        while time.time() < end:
            w.writerow(sample(args.device))
            time.sleep(args.interval)
