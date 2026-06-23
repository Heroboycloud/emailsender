# Example usage
sender = EmailSender(
    smtp_server="smtp.gmail.com",
    smtp_port=587,
    username="your_email@gmail.com",
    password="your_password_or_app_specific_password"
)

# Send a plaintext email
sender.send_email(
    to_email="recipient@example.com",
    subject="Hello from Python!",
    body="This is a test email sent using Python."
)

# Send an HTML email with attachments
sender.send_email(
    to_email=["recipient1@example.com", "recipient2@example.com"],
    subject="HTML Email with Attachments",
    body="<h1>Hello!</h1><p>This is an <b>HTML</b> email.</p>",
    body_type="html",
    attachments=["/path/to/file1.pdf", "/path/to/file2.jpg"]
)
