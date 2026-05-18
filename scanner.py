import os
import socket
import logging
from datetime import datetime
import requests  # Исправлено: requests вместо request

# --- LOGGING CONFIGURATION ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# --- ENVIRONMENT VARIABLES ---
TARGET = os.getenv("SCAN_TARGET", "127.0.0.1")
PORTS = [22, 80, 443, 3306]  # Добавил MySQL, раз он был в прошлой версии

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "868180330") # Дефолтный ID, если нет в env

def send_telegram(message):
    if not TOKEN:
        logging.error("Telegram token is missing in environment variables!")
        return
        
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML"}
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            logging.info("Alert successfully sent to Telegram.")
        else:
            logging.warning(f"TG API returned status code: {response.status_code}")
    except Exception as e:
        logging.error(f"Failed to send Telegram message: {e}")

def check_security():
    found_ports = []
    logging.info(f"Starting security scan for target: {TARGET}")

    # Словарь для красивого вывода сервисов
    service_map = {22: "SSH", 80: "HTTP", 443: "HTTPS", 3306: "MySQL"}

    for port in PORTS:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        if s.connect_ex((TARGET, port)) == 0:
            service_name = service_map.get(port, "Unknown")
            found_ports.append(f"<b>{port} ({service_name})</b>")
        s.close()

    if found_ports:
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        report = f"⚠️ <b>Security Alert!</b>\n\n<b>Target:</b> {TARGET}\n<b>Time:</b> {now}\n\n"
        report += "<b>Found open ports:</b>\n" + "\n".join(found_ports)
        
        logging.warning(f"Vulnerabilities found! Open ports: {', '.join(found_ports)}")
        send_telegram(report)
    else:
        logging.info("Scan finished. All ports are secure, no anomalies detected.")

if __name__ == "__main__":
    check_security()
