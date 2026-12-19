from collections import Counter

failed_users = Counter()
failed_ips = Counter()

total = 0
success = 0
failed = 0

with open("security_log.txt", "r") as file:
    for line in file:
        total += 1

        if "SUCCESS" in line:
            success += 1

        elif "FAILED" in line:
            failed += 1

            parts = line.split()
            user = parts[3].split("=")[1]
            ip = parts[4].split("=")[1]

            failed_users[user] += 1
            failed_ips[ip] += 1

print("=== DAY 21 SECURITY INVESTIGATION ===")
print("Total records:", total)
print("Successful logins:", success)
print("Failed logins:", failed)

print("\nFailed attempts by user:")

for user, count in failed_users.items():
    print(user, ":", count)

print("\nSecurity alerts:")

for user, count in failed_users.items():
    if count >= 3:
        print("ALERT: Repeated failed logins for", user)

print("\nInvestigation completed.")
