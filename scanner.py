import socket
import requests
from datetime import datetime

# --- НАСТРОЙКИ ---
TOKEN = "8614512641:AAGo-S1Bl7MEJUnlf-Tk_CzV-C6LWmAiz2I"
CHAT_ID = "868180330"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML"}
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Ошибка отправки в TG: {e}")

def check_security():
    target = "127.0.0.1"
    critical_ports = {22: "SSH", 443: "HTTPS", 80: "HTTP", 3306: "MySQL"}
    
    found_ports = []
    
    print(f"Начинаю сканирование...")
    
    for port, service in critical_ports.items():
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        if s.connect_ex((target, port)) == 0:
            found_ports.append(f"<b>{port} ({service})</b>")
        s.close()

    if found_ports:
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        report = f"⚠️ <b>Security Alert!</b>\n\nTarget: {target}\nTime: {now}\n\n"
        report += "Found open ports:\n" + "\n".join(found_ports)
        
        print("Нашел уязвимости! Отправляю в Telegram...")
        send_telegram(report)
        
        # Логируем
        with open("scan_report.log", "a") as f:
            f.write(f"{now} - Found: {', '.join(found_ports)}\n")
    else:
        print("Всё чисто, уведомление не требуется.")

if __name__ == "__main__":
    check_security()
