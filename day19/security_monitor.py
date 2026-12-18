from pathlib import Path
log_file = Path(__file__).with_name("security_log.txt")

total = 0
successful = 0
failed = 0
unknown_failures = 0

with open(log_file, "r") as file:
    for line in file:
        total += 1

        if "Successful Login" in line:
            successful += 1

        elif "Failed Login" in line:
            failed += 1

            if "User: unknown" in line:
                unknown_failures += 1

print("===== MINI SECURITY MONITOR =====")
print("Total Records:", total)
print("Successful Logins:", successful)
print("Failed Logins:", failed)
print("Unknown User Failures:", unknown_failures)

if unknown_failures >= 3:
    print("Alert: Suspicious activity needs investigation.")
else:
    print("Status: No alert from this basic rule.")

print("===== END OF REPORT =====")
