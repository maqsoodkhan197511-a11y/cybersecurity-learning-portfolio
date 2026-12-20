from collections import defaultdict

events = defaultdict(list)

with open("security_events.txt", "r") as file:
    for line in file:
        parts = line.strip().split()

        if len(parts) < 5:
            continue

        timestamp = parts[0] + " " + parts[1]
        status = parts[2]
        user = parts[3].split("=")[1]
        ip = parts[4].split("=")[1]

        events[(user, ip)].append((timestamp, status))

print("=== DAY 22 EVENT CORRELATION ===")

for (user, ip), records in events.items():
    failed = sum(status == "FAILED" for _, status in records)
    success = sum(status == "SUCCESS" for _, status in records)

    if failed >= 3 and success >= 1:
        print("\nSECURITY ALERT")
        print("User:", user)
        print("IP:", ip)
        print("Failed attempts:", failed)
        print("Successful logins:", success)
        print("Observation: Repeated failures followed by success.")
