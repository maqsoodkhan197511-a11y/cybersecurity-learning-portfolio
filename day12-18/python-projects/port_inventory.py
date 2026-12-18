print("===== CYBER SECURITY PORT INVENTORY =====")

ports = {
    22: "SSH - Secure Shell",
    53: "DNS - Domain Name System",
    80: "HTTP - Web Traffic",
    443: "HTTPS - Secure Web Traffic",
    3306: "MySQL - Database"
}

for port, service in ports.items():
    print("Port:", port, "| Service:", service)

print("===== REPORT COMPLETED =====")
