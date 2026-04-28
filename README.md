# SentinelScan: Python-based Security Port Scanner

## 📌 Overview
**SentinelScan** is a lightweight, proactive security monitoring tool designed to identify open critical ports and provide real-time alerts. It bridges the gap between manual system checks and complex monitoring suites.

## 🚀 Features
* **Automated Port Scanning:** Monitors critical services (SSH, HTTPS, Database, etc.).
* **Real-time Telegram Alerts:** Instant notifications via Telegram Bot API.
* **Persistent Logging:** All findings are stored in `scan_report.log` for audit trails.
* **Safe Execution:** Runs in a Python Virtual Environment (venv) to ensure system stability.

## 🛠 Tech Stack
* **Language:** Python 3.12+
* **Libraries:** `socket` (network checks), `requests` (API integration), `datetime` (logging).
* **Environment:** Linux / WSL.

## ⚙️ Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/python-security-lab.git](https://github.com/your-username/python-security-lab.git)
   cd python-security-lab
