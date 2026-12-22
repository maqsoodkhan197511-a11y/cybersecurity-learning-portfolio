print("=== DAY 25 INCIDENT RESPONSE WORKFLOW ===")

with open("incident_events.txt", "r") as file:
    events = file.readlines()

for event in events:
    if "CRITICAL" in event:
        print("\n[CRITICAL] Immediate escalation required")
        print(event.strip())

    elif "HIGH" in event:
        print("\n[HIGH] Investigate and escalate")
        print(event.strip())

    elif "WARNING" in event:
        print("\n[WARNING] Monitor and review")
        print(event.strip())

    elif "INFO" in event:
        print("\n[INFO] Normal security activity")
        print(event.strip())

print("\n=== RESPONSE WORKFLOW COMPLETED ===")
