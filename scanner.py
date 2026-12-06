import os
import requests
import smtplib
from email.mime.text import MIMEText

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_TO = os.getenv("EMAIL_TO", EMAIL_ADDRESS)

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

        # Example evidence condition:
        evidence_found = "Assets" in data.get("facts", {})

        with open("scan_output.txt", "w") as f:
            if evidence_found:
                f.write("EVIDENCE FOUND\n")
                f.write("Key 'Assets' detected in SEC data.\n")
            else:
                f.write("NO EVIDENCE FOUND\n")

            f.write("\nTop-level keys:\n")
            f.write(str(list(data.keys())[:10]))

        # Only send email if evidence exists
        if evidence_found:
            send_email("Evidence Found", "The scanner detected evidence in SEC data.")

    except Exception as e:
        with open("scan_output.txt", "w") as f:
            f.write("ERROR:\n")
            f.write(str(e))

        send_email("Scanner Error", str(e))

if __name__ == "__main__":
    scan_sec()
