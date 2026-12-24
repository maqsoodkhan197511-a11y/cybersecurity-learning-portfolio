from collections import defaultdict

failed = defaultdict(int)
success = defaultdict(int)
ips = defaultdict(set)

total = 0

with open("security_logs.txt", "r") as file:
    for line in file:
        parts = line.strip().split()

        if len(parts) != 5:
            continue

        date, time, user, ip, status = parts

        total += 1
        ips[user].add(ip)

        if status == "FAILED":
            failed[user] += 1
        elif status == "SUCCESS":
            success[user] += 1

print("=== DAY 29 SOC LOG INVESTIGATION ===")
print("Total Events:", total)

print("\nUSER LOGIN SUMMARY")

for user in sorted(set(failed) | set(success)):
    print("\nUser:", user)
    print("Failed Logins:", failed[user])
    print("Successful Logins:", success[user])
    print("IP Addresses:", ", ".join(sorted(ips[user])))

    if failed[user] >= 3 and success[user] >= 1:
        print("ALERT: Repeated failures followed by success")
