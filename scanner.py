import os
import socket
import logging
import requests

# ---------------- CONFIG ---------------- #

TARGET = os.getenv("SCAN_TARGET", "127.0.0.1")
PORTS = [22, 80, 443]

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# ---------------- LOGGING ---------------- #

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- SCANNER ---------------- #

def scan_port(host: str, port: int) -> bool:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            result = s.connect_ex((host, port))
            return result == 0
    except socket.error as e:
        logging.error(f"Socket error on port {port}: {e}")
        return False


def scan_target(host: str, ports: list) -> list:
    open_ports = []

    logging.info(f"Starting scan on {host}")

    for port in ports:
        if scan_port(host, port):
            logging.info(f"Port {port} is OPEN")
            open_ports.append(port)
        else:
            logging.info(f"Port {port} is CLOSED")

    return open_ports

# ---------------- TELEGRAM ---------------- #

def send_telegram_alert(message: str):
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        logging.warning("Telegram credentials not set")
        return

    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

    try:
        response = requests.post(url, json={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message
        })

        if response.status_code != 200:
            logging.error(f"Telegram API error: {response.text}")

    except requests.RequestException as e:
        logging.error(f"Failed to send Telegram alert: {e}")

# ---------------- MAIN ---------------- #

def main():
    open_ports = scan_target(TARGET, PORTS)

    if open_ports:
        message = f"⚠️ Open ports detected on {TARGET}: {open_ports}"
        send_telegram_alert(message)
    else:
        logging.info("No open ports detected")


if __name__ == "__main__":
    main()
