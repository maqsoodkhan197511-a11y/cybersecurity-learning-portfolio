from pathlib import Path
print("===== CYBER SECURITY LOG ANALYZER =====")

log_path = Path(__file__).with_name("security_log.txt")

with open(log_path, "r") as log_file:
    records = log_file.readlines()

failed_count = 0
successful_count = 0

for line in records:
    if "Failed Login" in line:
        failed_count += 1
    elif "Successful Login" in line:
        successful_count += 1

print("Total Log Records:", len(records))
print("Successful Logins:", successful_count)
print("Failed Login Attempts:", failed_count)

print("===== ANALYSIS COMPLETED =====")
