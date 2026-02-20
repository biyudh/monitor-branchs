# Enterprise Network Monitoring Dashboard

A lightweight enterprise monitoring dashboard built using Python and Flask to monitor branch network connectivity and device availability across multiple locations.

## 📌 Project Overview

This project is designed to monitor enterprise branch networks by:
- Checking reachability of branch IP addresses
- Monitoring uptime and downtime
- Displaying real-time status via a web dashboard
- Helping NOC teams quickly identify outages

This tool simulates real-world enterprise monitoring used in ISP and corporate environments.

---

## 🚀 Technologies Used

- Python 3
- Flask
- HTML / CSS
- Ping (ICMP monitoring)
- Local Server Deployment (Intranet)

---

## 🖥️ Features

- Branch IP monitoring
- Real-time device status (Up/Down)
- Web-based dashboard
- Lightweight and fast
- Easy to expand for SNMP or API integration
- Designed for ISP / Enterprise NOC use case

---

## 📊 Use Case

This project is useful for:

- ISPs monitoring branch routers
- Enterprise NOC teams
- Corporate infrastructure teams
- Internal network availability tracking

---

## 🛠️ Installation & Setup

```bash
git clone https://github.com/biyudh/monitor-branchs.git
cd monitor-branchs
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py

-----then open with----
http://127.0.0.1:5000
