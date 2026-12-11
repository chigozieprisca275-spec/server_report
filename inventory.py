import json

import csv
def load_servers(filename):
    try:
        with open(filename, "r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        print(f"Error: {filename} was not found.")


def count_servers(servers):
    running = 0
    stopped = 0
    for server in servers:
        if server["status"] == "running":
            running += 1
        else:
            stopped += 1

    return running, stopped

def find_missing_owner(servers):
    missing = []
    for server in servers:
        if "owner" not in server["tags"]:
            missing.append(server["name"])

    return missing

def find_high_cpu(servers):
    high_cpu = []
    for server in servers:
        if server["cpu"] >= 80:
            high_cpu.append(server)

    return high_cpu

def save_report(high_cpu_servers, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "env", "status", "cpu"])
        for server in high_cpu_servers:
            writer.writerow([server["name"], server["env"], server["status"], server["cpu"]])
    print(f"Report saved to {filename}")

servers = load_servers("servers.json")
if servers is not None:
    running, stopped = count_servers(servers)
    missing = find_missing_owner(servers)
    high_cpu_servers = find_high_cpu(servers)
    print(f"servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {', '.join(missing)}")
    print(f"High CPU (80%+): {', '.join(server['name'] for server in high_cpu_servers)}")
    save_report(high_cpu_servers, "report.csv")
    







                                 