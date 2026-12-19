from collections import Counter

log_file = "security_log.txt"

successful = 0
failed = 0
failed_users = Counter()

with open(log_file, "r") as file:
    for line in file:
        if "Login successful" in line:
            successful += 1

        elif "Failed login" in line:
            failed += 1

            if "user: " in line:
                username = line.split("user: ")[1].strip()
                failed_users[username] += 1

print("\n===== DAY 20 SECURITY LOG REPORT =====")
print("Total records:", successful + failed)
print("Successful logins:", successful)
print("Failed logins:", failed)

print("\nFailed login attempts by username:")
for username, count in failed_users.items():
    print(username, ":", count)

print("\nSuspicious activity:")
for username, count in failed_users.items():
    if count >= 3:
        print("ALERT:", username, "had", count, "failed attempts")

print("\nInvestigation completed.")
