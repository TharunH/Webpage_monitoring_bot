import smtplib,os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

def send_failure_email(e):
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    subject = "** Attention:CRM Response Check Failed **"
    body = f"""
    <body style="margin: 10px; padding: 10px; text-align: left;">
        <div style="background-color: #c2ebed; width: 50%; padding: 20px; border-radius: 10px;">
            <p>Dear Team,</p>
            <p>The CRM check failed. Please investigate the issue.</p>
            <p>The Error is {e}</p>
            <p>Last Checked: <strong>{current_time}</strong></p>
            <br>
            <b style="color: red;">Immediate attention is required.</b>
            <br>
            <p>Thanks,<br>Monitoring Team<br>DTSKILL Inc</p>
        </div>
    </body>
    """
    SMTP_SERVER = os.getenv("SMTP_SERVER")
    SMTP_PORT = os.getenv("SMTP_PORT")
    SENDER_EMAIL = os.getenv("SENDER_EMAIL")
    SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
    RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL")
    CC_EMAIL = os.getenv("CC_EMAIL")

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECIPIENT_EMAIL
    msg['Cc'] = CC_EMAIL
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'html'))

    try:
        with smtplib.SMTP(SMTP_SERVER, int(SMTP_PORT)) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            all_recipients = [RECIPIENT_EMAIL] + CC_EMAIL.split(',') if CC_EMAIL else [RECIPIENT_EMAIL]
            server.sendmail(SENDER_EMAIL, all_recipients, msg.as_string())

        print(f"Failure email sent. to {RECIPIENT_EMAIL}")
    except Exception as e:
        print(f"Failed to send email: {e}")
