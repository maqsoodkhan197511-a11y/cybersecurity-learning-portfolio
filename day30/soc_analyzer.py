from collections import defaultdict

failed = defaultdict(int)
success = defaultdict(int)
user_ips = defaultdict(set)

total = 0
alerts = []

with open("security_events.txt", "r") as file:
    for line in file:
        parts = line.strip().split()

        if len(parts) != 5:
            continue

        date, time, user, ip, status = parts

        if status not in ("FAILED", "SUCCESS"):
            continue

        total += 1
        user_ips[user].add(ip)

        if status == "FAILED":
            failed[user] += 1
        else:
            success[user] += 1

print("=== DAY 30 FINAL SOC ANALYSIS ===")
print("Total Events:", total)
print("Failed Logins:", sum(failed.values()))
print("Successful Logins:", sum(success.values()))

print("\n=== USER INVESTIGATION ===")

for user in sorted(set(failed) | set(success)):
    print("\nUser:", user)
    print("Failed:", failed[user])
    print("Successful:", success[user])
    print("IP:", ", ".join(sorted(user_ips[user])))

    if failed[user] >= 3 and success[user] >= 1:
        alerts.append(user)
        print("ALERT: Repeated failures followed by success")
    elif failed[user] >= 2:
        alerts.append(user)
        print("WARNING: Multiple failed login attempts")

print("\n=== FINAL INCIDENT ASSESSMENT ===")

if alerts:
    print("Users requiring investigation:", ", ".join(alerts))
    print("Priority: MEDIUM")
    print("Action: Review authentication logs and verify access.")
else:
    print("No suspicious login pattern detected.")
    print("Priority: LOW")

print("\nTraining exercise only. No real breach confirmed.")
