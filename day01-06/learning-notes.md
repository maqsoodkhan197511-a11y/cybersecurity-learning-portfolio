MY CYBER SECURITY COMMAND NOTEBOOK
Name: Cybersecurity Student

DAY 1 - BASIC COMMANDS

1. whoami
Kaam: Current Termux username dikhata hai.

2. uname -a
Kaam: Linux/Android system ki information dikhata hai.

3. nmap --version
Kaam: Nmap ka installed version dikhata hai.

DAY 2 - LINUX FILE COMMANDS

1. pwd
Kaam: Current folder ka address dikhata hai.

2. ls -la
Kaam: Folder ki tamam files aur details dikhata hai.

3. mkdir -p foldername
Kaam: Naya folder banata hai.

4. touch file.txt
Kaam: Nayi khaali file banata hai.

5. cat file.txt
Kaam: File ka text dikhata hai.

DAY 3 - NETWORKING FUNDAMENTALS

1. nslookup google.com
Kaam: Domain name ka IP address maloom karta hai.

2. nslookup cloudflare.com
Kaam: Cloudflare domain ke IP addresses check karta hai.

3. ping -c 4 1.1.1.1
Kaam: Internet connectivity test karta hai.

4. curl -I https://www.google.com
Kaam: Website ke HTTP response headers dikhata hai.

5. nmap -sn IP_ADDRESS
Kaam: Authorized network mein device ki discovery karta hai.

6. nmap -sT -Pn -p 80,443 IP_ADDRESS
Kaam: Apne authorized device ke TCP ports 80 aur 443 check karta hai.

NOTE:
IP_ADDRESS ki jagah apne authorized device ka current IP use karein.

DAY 4 - NETWORK SECURITY AND TLS

1. curl -I https://www.google.com
Kaam: Website ka HTTP response aur headers check karta hai.

2. curl -L -s -o /dev/null -w "HTTP Status: %{http_code}\n" https://google.com
Kaam: Redirect follow karke final HTTP status check karta hai.

3. curl -Iv --max-time 15 https://www.google.com
Kaam: HTTPS connection aur TLS handshake ki details dikhata hai.

4. curl -4 -Iv --max-time 15 https://www.google.com
Kaam: IPv4 ke zariye HTTPS connection test karta hai.

IMPORTANT:
HTTPS mein TLS data ko internet par encrypted rakhta hai.
HTTP 200 ka matlab request successful hai.

DAY 5 - DNS AND FIREWALL

1. nslookup google.com
Kaam: Default DNS server se Google ka IP address maloom karta hai.

2. nslookup google.com 1.1.1.1
Kaam: Cloudflare DNS server se Google ka IP address check karta hai.

3. nslookup cloudflare.com
Kaam: Cloudflare domain ke IP addresses maloom karta hai.

4. time nslookup google.com 1.1.1.1
Kaam: DNS lookup command ka total execution time dikhata hai.

5. curl -I --connect-timeout 5 https://www.google.com
Kaam: HTTPS connection aur website response test karta hai.

IMPORTANT:
DNS domain name ko IP address mein resolve karta hai.
Firewall network traffic ko rules ke mutabiq allow ya block karta hai.
Port 53 = DNS
Port 443 = HTTPS

DAY 6 - NETWORK MONITORING AND HOTSPOT SECURITY

1. ping -c 4 IP_ADDRESS
Kaam: Apne authorized device ki network connectivity test karta hai.

2. nmap --version
Kaam: Nmap ka installed version check karta hai.

3. nmap -sn -Pn IP_ADDRESS
Kaam: Authorized device ki host discovery karta hai.

4. nmap -sT -Pn -p 80,443 IP_ADDRESS
Kaam: Authorized device par TCP ports 80 aur 443 check karta hai.

5. ls -lh filename
Kaam: File ka size aur permissions dikhata hai.

6. cat filename
Kaam: File ka saved text dikhata hai.

IMPORTANT SECURITY NOTES:

WPA2-Personal aur WPA3-Personal Wi-Fi security modes hain.
Filtered port ka matlab firewall ya network filtering ki wajah se status clear nahi.
100% packet loss ka matlab ping ka koi reply nahi mila.
Iska matlab zaroori nahi ke device band hai.

NMAP SCANNING SIRF APNE YA AUTHORIZED NETWORK PAR KAREIN.

DAY 8 - NMAP NETWORK SCANNING

1. NMAP VERSION CHECK
Command:
nmap --version
Purpose: Check Nmap installation and version.
Installed version: Nmap 7.99

2. HOST DISCOVERY
Command:
nmap -sn -Pn IP_ADDRESS
Purpose: Check whether an authorized network device is reachable.
Result: Host is up.

3. TCP PORT SCANNING
Command:
nmap -sT -Pn -p 80,443 IP_ADDRESS
Purpose: Check TCP ports 80 and 443.
Result: Both ports were filtered.

4. SERVICE VERSION DETECTION
Command:
nmap -sV -Pn -p 80,443 IP_ADDRESS
Purpose: Attempt to identify services and their versions.
Result: Service versions could not be identified because ports were filtered.

5. OS DETECTION
Command:
nmap -O -Pn IP_ADDRESS
Purpose: Attempt to identify the target operating system.
Result: Root privileges required. Not available in normal unrooted Termux.

IMPORTANT TERMS:
Open: A service accepts connections on the port.
Closed: The port is reachable but no service is listening.
Filtered: Firewall or network filtering prevents Nmap from determining the port state.
-sV: Service and version detection.
-O: Operating system detection.
-sn: Host discovery without port scanning.
-sT: TCP connect scan.
-Pn: Skip host discovery and treat the target as online.

SAFETY:
Only scan your own devices and networks or systems for which you have explicit permission.
Replace IP_ADDRESS with the current IP of your authorized test device.
Do not root your Android phone just to perform OS detection.

DAY 8 PRACTICAL STATUS:
Nmap installation: Completed.
Host discovery: Successful.
TCP port scanning: Completed.
Service detection: Completed.
OS detection: Concept learned; root permission required.
Knowledge tests: Passed.

DAY 9 - PROFESSIONAL NETWORK SECURITY REPORT

1. REPORT INFORMATION
Training: Cyber Security Practical Training
Day: 9
Tool: Nmap 7.99
Test Date: 12 December 2026
Scan Time: 20:11 (+0500)
Target: Authorized personal test device
Target IP: [ANONYMIZED]
Scan Type: TCP Connect Scan

2. COMMAND USED
nmap -sT -Pn -p 80,443 [ANONYMIZED]

3. SCAN RESULTS
Host Status: Up
Port 80/tcp: Filtered (HTTP)
Port 443/tcp: Filtered (HTTPS)
Scan Duration: 3.75 seconds

4. OBSERVATION
The target device was reachable during the scan.
Both selected TCP ports returned a filtered state.

5. TECHNICAL FINDING
Port filtering prevented Nmap from determining
whether services were listening on these ports.
No open ports were confirmed in this scan.
This result does not prove that the device
has a vulnerability or has been compromised.

6. SECURITY RECOMMENDATIONS
- Use WPA2 or WPA3 Wi-Fi security as supported.
- Keep a strong and unique hotspot password.
- Review connected devices regularly.
- Remove unknown devices from the hotspot.
- Check firewall and network security settings.

7. FINAL CONCLUSION
The authorized network scan was completed.
The target host was reachable.
Ports 80 and 443 were reported as filtered.
Further authorized testing would be needed
to determine the actual service status.

8. IMPORTANT REPORTING CONCEPTS
Observation: What was seen during testing.
Finding: Technical meaning of the result.
Recommendation: Suggested security improvements.
Conclusion: Summary based on available evidence.

9. KNOWLEDGE TESTS
Filtered port interpretation: Passed.
Recommendation purpose: Passed.

DAY 9 PRACTICAL STATUS:
Nmap scan analysis: Completed.
Observation writing: Completed.
Technical finding: Completed.
Security recommendations: Completed.
Professional report: Saved in notebook.

SAFETY:
Testing was performed on an authorized personal
hotspot device. Only scan systems for which
you have explicit permission.


DAY 10 - DNS SERVICE SECURITY ASSESSMENT
Date: 13 December 2026

1. Scanned localhost TCP port 53.
2. Identified DNS service using Nmap -sV.
3. Detected service version: dnsmasq 2.89.
4. Learned that an open port is not automatically a vulnerability.
5. Learned that an old software version does not prove a device is hacked.
6. UDP scan could not be completed because Android Termux requires root privileges.
7. Prepared a professional DNS Security Assessment Report.
8. Saved report in:
   ~/cyber-lab/reports/day10-dns-assessment.txt
9. Created and verified backup in Android Documents.

DAY 10 STATUS: PRACTICAL REPORT COMPLETED

DAY 11 - PYTHON PROGRAMMING BASICS
Date: 13 December 2026

1. Updated Termux package information.
2. Checked installed packages using pkg upgrade.
3. Installed Python 3.13.13.
4. Verified PIP version 26.1.2.
5. Practiced Python interpreter.
6. Learned print() function.
7. Practiced addition and multiplication.
8. Learned variables, strings and numbers.
9. Created a DNS Security Report using Python.
10. Saved project:
    ~/cyber-lab/python-projects/dns_security_report.py
11. Successfully executed the Python program.
12. Copied project to Android Documents.
13. Verified project backup.

NOTE:
This Python program displays previously recorded DNS scan
information. It does not perform an actual network scan.

DAY 11 STATUS: PYTHON BASICS PRACTICAL COMPLETED

DAY 12 - PYTHON INPUT, CONDITIONS AND LOGIN CHECKER
Date: 14 December 2026

1. Practiced Python input() function.
2. Learned how to store user information in variables.
3. Displayed username and age using print().
4. Learned int() to convert text into an integer.
5. Practiced basic arithmetic using variables.
6. Learned if/else decision-making.
7. Practiced nested if/else conditions.
8. Created Python project:
   login_checker.py
9. Tested correct username and password.
10. Tested incorrect password.
11. Tested incorrect username.
12. All three practical tests passed.
13. Copied project to Android Documents.
14. Verified the backup successfully.

SECURITY NOTE:
This is a local educational demonstration.
The practice password is hardcoded and is not secure
for real-world authentication.

DAY 12 STATUS: PYTHON LOGIN CHECKER PRACTICAL COMPLETED

DAY 13 - PYTHON LOOPS AND PORT INVENTORY PROJECT
Date: 14 December 2026

1. Practiced for loops using range().
2. Displayed counting from 1 to 5.
3. Generated even numbers using range() step.
4. Practiced a simulated failed-login attempt counter.
5. Learned while loops and incrementing a counter.
6. Practiced break to stop a loop.
7. Practiced continue to skip an iteration.
8. Practiced looping through a list of common network ports.
9. Created a Python Network Port Inventory project:
   ~/cyber-lab/python-projects/port_inventory.py
10. Used a dictionary to associate port numbers with service names.
11. Used for loop and dictionary items() to display entries.
12. Executed the project successfully.
13. Copied project to Android Documents and verified backup.

NOTE:
The port inventory is a static educational reference.
It does not scan a network or check whether any port is open.

DAY 13 STATUS: PYTHON LOOPS AND PORT INVENTORY PROJECT COMPLETED

DAY 14 - PYTHON FUNCTIONS AND SECURITY REPORT GENERATOR
Date: 15 December 2026

1. Learned how to create functions using def.
2. Created and executed security_report().
3. Practiced function parameters and arguments.
4. Created student_report() using name and topic.
5. Learned the return statement.
6. Practiced returning and displaying a security score.
7. Created risk_report() using port and status.
8. Practiced if/else conditions inside a function.
9. Created Cyber Security Report Generator:
   ~/cyber-lab/python-projects/security_report_generator.py
10. Generated a report using student name, port and status.
11. Executed the project successfully.
12. Copied the project to Android Documents.
13. Verified the backup successfully.

NOTE:
This is an educational report generator.
It does not perform an actual network scan or
confirm whether a port is vulnerable.

DAY 14 STATUS: PYTHON FUNCTIONS AND REPORT GENERATOR COMPLETED

DAY 15 - PYTHON FILE HANDLING & CYBER SECURITY LOG ANALYSIS
Date: 15 December 2026

Topics Practiced:
1. Creating a security log file using open().
2. Writing security records using write().
3. Reading file content using read().
4. Reading records using readlines().
5. Counting failed login attempts using a for loop and if condition.
6. Counting successful login attempts.
7. Creating a Python Log Analyzer project.

Project:
log_analyzer.py

Project Location:
~/cyber-lab/python-projects/log_analyzer.py

Sample Log Analysis Results:
Total Log Records: 3
Successful Logins: 1
Failed Login Attempts: 2

Project Execution:
SUCCESSFUL

Android Documents Backup:
log_analyzer.py

Practical Status:
PYTHON FILE HANDLING AND LOG ANALYSIS COMPLETED.

Note:
This project analyzes manually created sample security logs. It does not perform live network monitoring or detect real-time attacks.

DAY 16 - BLUE TEAM FUNDAMENTALS
Date: 16 December 2026

Topics Practiced:
1. Introduction to Blue Team and defensive cybersecurity.
2. Creating sample security incident logs.
3. Filtering failed login records using grep.
4. Identifying repeated failed login attempts.
5. Counting unknown user login failures.
6. Checking successful login records.
7. Understanding suspicious login activity.
8. Preparing a Blue Team Incident Report using Python.

Sample Incident Findings:
Total Log Records: 6
Successful Logins: 2
Failed Login Attempts: 4
Unknown User Failed Attempts: 3
Admin Failed Attempts: 1

Initial Incident Priority:
Medium - Further Investigation Required.

Python Project:
blue_team_report.py

Project Location:
~/cyber-lab/python-projects/blue_team_report.py

Project Execution:
SUCCESSFUL

Android Documents Backup:
blue_team_report.py

Practical Status:
BLUE TEAM FUNDAMENTALS AND INCIDENT REPORTING PRACTICED.

Note:
All incident records are fictional training data. The report does not confirm a real cyber attack or unauthorized access.

===== DAY 17 – ETHICAL HACKING LAB FUNDAMENTALS =====
Date: 16 December 2026

Practical Activities:
1. Created and verified personal lab environment details.
2. Checked Nmap, Python and curl availability.
3. Created lab_scope.txt defining authorized testing boundaries.
4. Created security_checklist.txt.
5. Verified localhost using ping 127.0.0.1.
6. Performed basic TCP port check on localhost using Nmap.
7. Checked 20 common TCP ports: 0 open, 20 closed.
8. Created and executed localhost_assessment.py.
9. Backed up project files to Android Documents.

Learning:
- Ethical hacking requires permission and a defined scope.
- Localhost address: 127.0.0.1.
- Closed ports do not prove a device is vulnerability-free.

Status: Practical work in progress.
===== END OF DAY 17 ENTRY =====


===== DAY 18 – PROFESSIONAL SECURITY REPORTING =====
Date: 17 December 2026

Practical Activities:
1. Created a dedicated cybersecurity reports folder.
2. Created a professional security report template.
3. Learned Critical, High, Medium, Low and Informational risk levels.
4. Created localhost security finding record LAB-001.
5. Recorded Nmap evidence from the authorized localhost scan.
6. Created Python professional_report.py.
7. Executed the Python report generator successfully.
8. Generated professional_security_report.txt.
9. Backed up report files to Android Documents.

Learning:
- Professional reports must include scope, findings and evidence.
- Risk levels must be supported by evidence.
- Recommendations should be practical and clear.
- Assessment limitations must be documented.

Status: Practical work completed.
===== END OF DAY 18 ENTRY =====


===== DAY 19 – PRACTICAL CYBERSECURITY PROJECT =====
Date: 17 December 2026

Project: Mini Security Monitoring System

Practical Activities:
1. Created a dedicated Day 19 project folder.
2. Created a fictional security log containing 7 records.
3. Developed security_monitor.py using Python.
4. Counted total, successful and failed login records.
5. Detected 3 failed attempts by an unknown user.
6. Generated a suspicious activity alert using a basic rule.
7. Saved the output in security_monitor_report.txt.
8. Backed up all three project files to Android Documents.

Results:
- Total Records: 7
- Successful Logins: 2
- Failed Logins: 5
- Unknown User Failures: 3
- Alert: Further investigation needed.

Learning:
- Python log analysis.
- File handling and conditional statements.
- Basic security monitoring and alert generation.
- Saving and backing up security reports.

Note: All log records are fictional training data. The alert does not prove an actual cyberattack.

Status: Practical project completed.
===== END OF DAY 19 ENTRY =====
