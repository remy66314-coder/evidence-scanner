import requests
import smtplib
from email.mime.text import MIMEText

EMAIL_ADDRESS = "YOUR_EMAIL@gmail.com"
EMAIL_PASSWORD = "YOUR_APP_PASSWORD"
EMAIL_TO = "remy66314@gmail.com"

def send_email(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = EMAIL_TO

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, EMAIL_TO, msg.as_string())

def scan_sec():
    url = "https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json"
    headers = {"User-Agent": "evidence-scanner"}

    try:
        data = requests.get(url, headers=headers).json()
        send_email("SEC Scan Complete", "Scanner ran successfully.")
    except Exception as e:
        send_email("Scanner Error", str(e))

if __name__ == "__main__":
    scan_sec()
