# Day 9 – Professional Network Security Report
- Training: Cyber Security Practical Training
- Day: 9
- Test Date: 12 December 2026
- Tool: Nmap 7.99
- Target: Authorized personal test device
- Target IP: Anonymized for privacy
- Scan Type: TCP Connect Scan

## Scan Results
- Host Status: Up
- Port 80/tcp: Filtered (HTTP)
- Port 443/tcp: Filtered (HTTPS)
- Scan Duration: 3.75 seconds

## Observations
- The authorized target was reachable during the scan.
- Both selected TCP ports returned a filtered state.
- Filtered status does not confirm an open service or vulnerability.

## Recommendations
- Review firewall rules on the authorized device.
- Expose only necessary network services.
- Continue testing only within an approved scope.

## Safety
Testing was performed on an authorized personal hotspot device.
The original private IP address has been removed for privacy.

## Limitations
This assessment checked only two TCP ports.
It was not a complete security audit.
