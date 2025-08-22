import psutil, requests, socket, time, json, configparser
from pathlib import Path

cfg = configparser.ConfigParser()
cfg.read(Path(__file__).with_name("config.ini"))

ENDPOINT = cfg.get("agent", "endpoint")
API_KEY = cfg.get("agent", "api_key")
INTERVAL = cfg.getint("agent", "interval_seconds", fallback=15)
HOSTNAME = socket.gethostname()

def collect():
    procs = []
    for p in psutil.process_iter(["pid","ppid","name","cmdline","memory_info","memory_percent"]):
        try:
            cpu = p.cpu_percent(interval=None)
            mi = p.info.get("memory_info")
            procs.append({
                "pid": p.info["pid"],
                "ppid": p.info.get("ppid"),
                "name": p.info.get("name"),
                "cpu_percent": cpu,
                "rss_bytes": getattr(mi,"rss",0) if mi else None,
                "mem_percent": p.info.get("memory_percent"),
                "cmdline": " ".join(p.info.get("cmdline") or [])
            })
        except: continue
    return procs

def send(data):
    headers = {"X-API-Key": API_KEY, "Content-Type":"application/json"}
    r = requests.post(ENDPOINT, headers=headers, data=json.dumps(data))
    print(r.status_code, r.text)

def main():
    while True:
        payload = {"hostname": HOSTNAME, "processes": collect()}
        send(payload)
        time.sleep(INTERVAL)

if __name__ == "__main__":
    main()
