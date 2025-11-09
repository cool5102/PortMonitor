import subprocess
import time
import json
import os
import argparse
from datetime import datetime

def run_nmap(target):
    print(f"[+] Scanning target: {target}")
    result = subprocess.run(
        ["nmap", "-Pn", "-T4", "--top-ports", "100", target],
        capture_output=True, text=True
    )
    return result.stdout

def parse_open_ports(scan_output):
    ports = []
    for line in scan_output.splitlines():
        if "/tcp" in line and "open" in line:
            port = line.split("/")[0].strip()
            ports.append(int(port))
    return ports

def save_results(target, ports):
    os.makedirs("results", exist_ok=True)
    file_name = f"results/scan_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(file_name, "w") as f:
        json.dump({"target": target, "ports": ports, "time": str(datetime.now())}, f, indent=4)
    return file_name

def load_last_results():
    if not os.path.exists("results"):
        return None
    files = sorted(
        [f for f in os.listdir("results") if f.startswith("scan_")],
        key=lambda x: os.path.getmtime(os.path.join("results", x))
    )
    if len(files) < 1:
        return None
    with open(os.path.join("results", files[-1]), "r") as f:
        return json.load(f)

def compare_results(old_ports, new_ports):
    opened = list(set(new_ports) - set(old_ports))
    closed = list(set(old_ports) - set(new_ports))
    return opened, closed

def monitor(target, interval):
    print(f"[+] Monitoring {target} every {interval} seconds...\n")
    while True:
        scan_output = run_nmap(target)
        new_ports = parse_open_ports(scan_output)
        save_results(target, new_ports)

        last_scan = load_last_results()
        if last_scan:
            old_ports = last_scan["ports"]
            opened, closed = compare_results(old_ports, new_ports)

            if opened or closed:
                print(f"\n[!] Port change detected on {target} at {datetime.now().strftime('%H:%M:%S')}")
                if opened:
                    print(f"  [+] Newly opened ports: {opened}")
                if closed:
                    print(f"  [-] Recently closed ports: {closed}")
            else:
                print(f"[=] No port changes detected ({datetime.now().strftime('%H:%M:%S')})")

        time.sleep(interval)

def main():
    parser = argparse.ArgumentParser(description="PortMonitor - Real-time port change detector")
    parser.add_argument("target", help="Target IP or domain")
    parser.add_argument("--interval", type=int, default=300, help="Interval between scans (seconds)")
    args = parser.parse_args()

    monitor(args.target, args.interval)

if __name__ == "__main__":
    main()
