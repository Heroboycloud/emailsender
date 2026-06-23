import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

class EmailSender:
    """
    A class to send emails via SMTP.

    Args:
        smtp_server (str): SMTP server address (e.g., 'smtp.gmail.com').
        smtp_port (int): SMTP port (e.g., 587 for TLS).
        username (str): SMTP username (email address).
        password (str): SMTP password or app-specific password.
        use_tls (bool): Whether to use TLS (default: True).
    """

    def __init__(self, smtp_server, smtp_port, username, password, use_tls=True):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password
        self.use_tls = use_tls

    def send_email(
        self,
        to_email,
        subject,
        body,
        body_type="plain",
        from_email=None,
        cc_emails=None,
        bcc_emails=None,
        attachments=None
    ):
        """
        Send an email.

        Args:
            to_email (str or list): Recipient email(s).
            subject (str): Email subject.
            body (str): Email body content.
            body_type (str): 'plain' or 'html' (default: 'plain').
            from_email (str): Sender email (defaults to username if None).
            cc_emails (str or list): CC email(s) (optional).
            bcc_emails (str or list): BCC email(s) (optional).
            attachments (list): List of file paths to attach (optional).

        Returns:
            bool: True if email was sent successfully.
        """
        # Convert single email strings to lists
        if isinstance(to_email, str):
            to_email = [to_email]
        if cc_emails and isinstance(cc_emails, str):
            cc_emails = [cc_emails]
        if bcc_emails and isinstance(bcc_emails, str):
            bcc_emails = [bcc_emails]

        from_email = from_email or self.username

        # Create the MIME message
        msg = MIMEMultipart()
        msg['From'] = from_email
        msg['To'] = ', '.join(to_email)
        msg['Subject'] = subject

        if cc_emails:
            msg['Cc'] = ', '.join(cc_emails)
        if bcc_emails:
            msg['Bcc'] = ', '.join(bcc_emails)

        # Attach the body
        msg.attach(MIMEText(body, body_type))

        # Handle attachments
        if attachments:
            for file_path in attachments:
                if not os.path.isfile(file_path):
                    raise FileNotFoundError(f"Attachment not found: {file_path}")

                part = MIMEBase('application', 'octet-stream')
                with open(file_path, 'rb') as file:
                    part.set_payload(file.read())
                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename="{os.path.basename(file_path)}"'
                )
                msg.attach(part)

        # Combine all recipients
        all_recipients = to_email.copy()
        if cc_emails:
            all_recipients.extend(cc_emails)
        if bcc_emails:
            all_recipients.extend(bcc_emails)

        # Send the email
        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                if self.use_tls:
                    server.starttls()
                server.login(self.username, self.password)
                server.sendmail(from_email, all_recipients, msg.as_string())
            return True
        except Exception as e:
            print(f"Failed to send email: {e}")
            return False
