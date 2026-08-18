import smtplib
from email.message import EmailMessage

# 1. Setup email content
msg = EmailMessage()
msg['Subject'] = 'Hello from Python!'
msg['From'] = 'your_email@gmail.com'
msg['To'] = 'recipient_email@example.com'
msg.set_content('This is a test message sent using Python code.')

# 2. Connect to server and send
# Note: For Gmail, use an "App Password", not your normal login password.
try:
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login('your_email@gmail.com', 'your_app_password')
        server.send_message(msg)
    print("Email sent successfully!")
except Exception as e:
    print(f"Failed to send email: {e}")
