from collections import Counter

ip_count = Counter()

with open("security_log.txt", "r") as file:
    for line in file:
        if "FAILED" in line:
            parts = line.split()
            ip = parts[4].split("=")[1]
            ip_count[ip] += 1

print("=== IP INVESTIGATION ===")

for ip, count in ip_count.items():
    print(f"{ip} : {count} failed attempts")

print("\nIP investigation completed.")
