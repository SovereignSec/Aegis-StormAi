import json
import os

def run(target):
    filename = "results.json"
    if not os.path.exists(filename):
        return "[-] No report file found yet."

    with open(filename, 'r') as f:
        try:
            data = json.load(f)
        except:
            return "[-] Error reading database."

    report = f"\n=== Aegis-Storm Intelligence Report for {target} ===\n"
    found = False

    for entry in data:
        if entry['target'] == target:
            found = True
            report += f"\n[Module]: {entry['module']}\n"
            report += f"[Time]: {entry['timestamp']}\n"
            report += f"[Data]: {entry['result']}\n"
            report += "-"*30

    if not found:
        return f"[-] No records found for {target}."

    return report
