import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import logging

log = logging.getLogger(__name__)


class EmailUtils:
    def __init__(self, smtp_host: str, smtp_port: int, sender: str, password: str):
        self._host = smtp_host
        self._port = smtp_port
        self._sender = sender
        self._password = password

    def send_report(self, recipients: list[str], subject: str, body: str, attachment_path: str = None) -> None:
        msg = MIMEMultipart()
        msg["From"] = self._sender
        msg["To"] = ", ".join(recipients)
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "html"))

        if attachment_path and os.path.exists(attachment_path):
            with open(attachment_path, "rb") as f:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(attachment_path)}")
            msg.attach(part)

        with smtplib.SMTP(self._host, self._port) as server:
            server.starttls()
            server.login(self._sender, self._password)
            server.sendmail(self._sender, recipients, msg.as_string())
            log.info(f"Report email sent to: {recipients}")
