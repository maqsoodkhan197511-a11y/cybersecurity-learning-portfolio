print("=== DAY 26 INCIDENT PRIORITIZATION ===")

priority_actions = {
    "CRITICAL": "Immediate response and escalation",
    "HIGH": "Urgent investigation",
    "MEDIUM": "Investigate and monitor",
    "LOW": "Routine monitoring"
}

counts = {
    "CRITICAL": 0,
    "HIGH": 0,
    "MEDIUM": 0,
    "LOW": 0
}

with open("incidents.txt", "r") as file:
    for line in file:
        parts = line.strip().split("|")

        incident_id = parts[0].strip()
        severity = parts[1].strip()
        event = parts[2].strip()
        asset = parts[3].strip()

        counts[severity] += 1

        print("\nIncident:", incident_id)
        print("Severity:", severity)
        print("Event:", event)
        print("Asset:", asset)
        print("Action:", priority_actions[severity])

print("\n=== INCIDENT SUMMARY ===")

for severity, total in counts.items():
    print(severity, ":", total)

print("\nTotal Incidents:", sum(counts.values()))
print("=== ANALYSIS COMPLETED ===")
