alert_count = {
    "LOW": 0,
    "MEDIUM": 0,
    "HIGH": 0,
    "CRITICAL": 0
}

print("=== DAY 24 SOC ALERT INVESTIGATION ===")

with open("soc_alerts.txt", "r") as file:
    for line in file:
        parts = line.split()

        if len(parts) < 3:
            continue

        severity = parts[2]

        if severity in alert_count:
            alert_count[severity] += 1

            print("Alert:", line.strip())
            print("Priority:", severity)
            print("-------------------------")

print("\n=== ALERT SUMMARY ===")

for level, count in alert_count.items():
    print(level, ":", count)

print("Total alerts:", sum(alert_count.values()))
