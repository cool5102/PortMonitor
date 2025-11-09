# 🛰️ PortMonitor — Real-Time Port Change Detector

**Developer:** Dilshad ([@cool5102](https://github.com/cool5102))  
**Category:** Python Network Automation / Cybersecurity Tool  

---

## 📌 Overview
**PortMonitor** is a Python-based tool that monitors open ports on any target (local or remote) and detects changes over time.  
It compares new scan results with previous ones and reports any newly opened or closed ports.

Perfect for network admins, security engineers, and automation enthusiasts who want to track changes on servers or IoT devices.

---

## ⚙️ Features
- ✅ Detects new open or closed ports automatically  
- ✅ Saves results in timestamped JSON reports  
- ✅ Works on **Windows, Linux, and macOS**  
- ✅ Simple command-line usage  
- ✅ Uses **Nmap** under the hood for reliable scanning  

---

## 🧩 Requirements

- **Python 3.8+**
- **Nmap** installed and available in system PATH  
- Libraries:



🧠 Notes

Run with admin/sudo for best results.

Interval default: 300 seconds (5 minutes).

Can be adapted for email or webhook alerts easily.
