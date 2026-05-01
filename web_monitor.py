import requests,os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from dotenv import load_dotenv
from send_mail import send_failure_email

load_dotenv()
# Website End points goes here
URL = os.getenv("URL")
URL2= os.getenv("URL2")
URL3 = os.getenv("URL3")


SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = os.getenv("SMTP_PORT")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD") 
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL")
CC_EMAIL = os.getenv("CC_EMAIL")


 
def check_and_notify(responses, environment_name):
    """
    Checks the status codes of responses and sends a failure email if any response fails.
    """
    failed = []
    for i, response in enumerate(responses, start=1):
        if response.status_code != 200:
            failed.append(f"Response {i} failed with status code: {response.status_code}")
    
    if failed:
        # Combine all failed messages for the email body
        error_message = f"{environment_name} check failed:\n" + "\n".join(failed)
        print(error_message)
        send_failure_email(error_message)
    else:
        print(f"{environment_name} is running smoothly. All status codes are 200.")



def check_and_notify(urls, environment_name):
    """
    Checks the status codes of responses for a given environment.
    If any response fails, sends a failure email and continues to check the others.
    """
    for i, url in enumerate(urls, start=1):
        try:
            response = requests.get(url)
            if response.status_code != 200:
                error_message = f"{environment_name} - '{url}' failed with status code: {response.status_code}"
                print(error_message)
                send_failure_email(error_message)
            else:
                print(f"{environment_name} - '{url}' is running smoothly. Status Code: {response.status_code}")
               
        except requests.exceptions.RequestException as e:
            error_message = f"{environment_name} - '{url}' encountered an error: {str(e)}"
            print(error_message)
            send_failure_email(error_message)


if __name__ == "__main__":
    try:
        # QA Environment
        qa_urls = [URL, URL2,URL3]
        check_and_notify(qa_urls, "DTSKILL and LAYG")

       
    
    except Exception as e:
        # Global exception handling for unforeseen errors
        print(f"Critical error: {e}")
        send_failure_email(f"Critical error occurred: {str(e)}")