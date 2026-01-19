# Packet Analysis Tool

## Project Description
This mini project is a simple packet analysis tool developed using Python and Scapy.
It captures live network packets and analyzes them to detect suspicious activities such as:
- Communication from suspicious IP addresses
- Possible port scanning attacks

This project is developed as part of a Cyber Security mini project for internship/academic purposes.

---

## Objectives
- Capture live network traffic
- Analyze packets for security threats
- Generate reports for detected anomalies

---

## Tools & Technologies
- Python
- Scapy
- Linux (Kali)

---

## How It Works
1. Captures live packets from the network interface
2. Inspects IP and TCP headers
3. Detects:
   - Suspicious IP communication
   - TCP SYN packets (possible port scan)
4. Logs detected threats into a report file

---

## Installation & Execution

### Install Dependencies
```bash
pip install scapy
