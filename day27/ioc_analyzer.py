print("=== DAY 27 IOC ANALYSIS ===")

counts = {
    "IP": 0,
    "DOMAIN": 0,
    "HASH": 0
}

with open("ioc_indicators.txt", "r") as file:
    for line in file:
        parts = line.strip().split("|")

        ioc_id = parts[0].strip()
        ioc_type = parts[1].strip()
        indicator = parts[2].strip()
        description = parts[3].strip()

        if ioc_type in counts:
            counts[ioc_type] += 1

        print("\nIOC ID:", ioc_id)
        print("Type:", ioc_type)
        print("Indicator:", indicator)
        print("Description:", description)

print("\n=== IOC SUMMARY ===")

for ioc_type, total in counts.items():
    print(ioc_type, ":", total)

print("\nTotal Indicators:", sum(counts.values()))
print("=== IOC ANALYSIS COMPLETED ===")
