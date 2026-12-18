# Day 8 – Nmap Network Scanning Report
- Tool: Nmap 7.99
- Environment: Android Termux
- Scope: Authorized device/network only
- Assessment Type: Basic Network Scanning

## 1. Host Discovery
- Purpose: Check whether an authorized device is reachable.
- Result: Host was reported as up.

## 2. TCP Port Scanning
- Ports checked: 80 and 443
- Scan type: TCP Connect Scan
- Result: Both ports were filtered.

## 3. Service Version Detection
- Attempted service identification on ports 80 and 443.
- Service versions could not be identified because both ports were filtered.

## 4. Operating System Detection
- Attempted Nmap OS detection.
- Root privileges were required.
- OS detection could not be completed in unrooted Termux.

## Safety
Testing was restricted to authorized devices and networks.
No unauthorized scanning was performed.

## Limitations
- Both selected TCP ports were filtered.
- Service versions could not be confirmed.
- Operating system details could not be identified.
- This exercise was not a complete security audit.
