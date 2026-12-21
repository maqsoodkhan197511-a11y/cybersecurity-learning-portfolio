severity_count = {
    "LOW": 0,
    "MEDIUM": 0,
    "HIGH": 0,
    "CRITICAL": 0
}

print("=== DAY 23 SECURITY SEVERITY CLASSIFICATION ===")

with open("security_events.txt", "r") as file:
    for line in file:
        if "INFO" in line:
            severity = "LOW"
        elif "WARNING" in line:
            severity = "MEDIUM"
        elif "ERROR" in line:
            severity = "HIGH"
        elif "CRITICAL" in line:
            severity = "CRITICAL"
        else:
            continue

        severity_count[severity] += 1

        print("Event:", line.strip())
        print("Severity:", severity)
        print("-------------------------")

print("\n=== FINAL SUMMARY ===")

for level, count in severity_count.items():
    print(level, ":", count)
