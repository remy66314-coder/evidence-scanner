import os
import requests
import smtplib
from email.mime.text import MIMEText

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_TO = os.getenv("EMAIL_TO")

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
    headers = {"User-Agent": "remy66314-evidence-scanner-contact@example.com"}

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()

        # Save output for GitHub Actions
        with open("scan_output.txt", "w") as f:
            f.write("SEC scan completed successfully.\n")
            f.write(f"Keys found: {list(data.keys())[:10]}")

        send_email("SEC Scan Complete", "Scanner ran successfully.")

    except Exception as e:
        with open("scan_output.txt", "w") as f:
            f.write("ERROR:\n")
            f.write(str(e))

        send_email("Scanner Error", str(e))

if __name__ == "__main__":
    scan_sec()
