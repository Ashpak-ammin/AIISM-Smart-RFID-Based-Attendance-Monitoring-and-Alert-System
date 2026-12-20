"""Local attendance dashboard. Run with --demo or --port COM3."""
import argparse
import csv
import json
import threading
import time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG = ROOT / "attendance.csv"
records = []

def record(card):
    now = datetime.now()
    day = now.strftime("%Y-%m-%d")
    if any(r["card"] == card and r["date"] == day for r in records):
        return
    row = {"card": card, "date": day, "time": now.strftime("%H:%M:%S")}
    records.append(row)
    with LOG.open("a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([row["date"], row["time"], card])

def listen(port):
    import serial
    with serial.Serial(port, 9600, timeout=1) as device:
        while True:
            line = device.readline().decode("ascii", errors="ignore").strip()
            if line.startswith("SCAN,") and len(line) > 5:
                record(line[5:])

def demo():
    for card in ["DEMO001", "DEMO002", "DEMO003"]:
        record(card)
        time.sleep(3)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/data":
            body = json.dumps(records[::-1]).encode()
            kind = "application/json"
        else:
            body = (ROOT / "dashboard.html").read_bytes()
            kind = "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--demo", action="store_true")
    mode.add_argument("--port")
    args = parser.parse_args()
    threading.Thread(target=demo if args.demo else listen,
                     args=() if args.demo else (args.port,), daemon=True).start()
    print("Open http://127.0.0.1:8000")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
