print("===== CYBER SECURITY REPORT GENERATOR =====")

def security_report(name, port, status):
    print("Student:", name)
    print("Port:", port)
    print("Status:", status)

    if status == "OPEN":
        print("Result: Further security review needed")
    else:
        print("Result: Port is not reported open")

    print("===== REPORT COMPLETED =====")

security_report("Student", 53, "OPEN")
