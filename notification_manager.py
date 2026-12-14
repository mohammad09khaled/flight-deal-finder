import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()


class NotificationManager:
    def __init__(self):
        self.myemail = os.environ["EMAIL_ADDRESS"]
        self.mypassword = os.environ["EMAIL_PASSWORD"]
        self.smtp_host = os.environ.get("SMTP_HOST", "smtp.gmail.com")

    def send_email(self, message_body=None):
        msg = EmailMessage()
        msg["Subject"] = "Low price flight alert!"
        msg["From"] = self.myemail
        msg["To"] = self.myemail
        msg.set_content(message_body)

        with smtplib.SMTP(self.smtp_host, 587) as connection:
            connection.starttls()
            connection.login(self.myemail, self.mypassword)
            connection.send_message(msg)
