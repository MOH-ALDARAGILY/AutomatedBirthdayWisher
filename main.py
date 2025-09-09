import os
import pathlib
import smtplib

from dotenv import load_dotenv

from custom_message import CustomMessage
from letters import Letters
from quotes import Quotes
from attachments import Attachments
from data_sheet import DataSheet
from email_body import EmailBody

load_dotenv()

DEFAULT_EMAIL_SUBJECT = "Automated Birthday Wisher"
ATTACHMENTS_DIR = pathlib.Path("attachments")
QUOTES_PATH = pathlib.Path("data/quotes.txt")
LETTERS_DIR = pathlib.Path("letter_templates")
DATA_PATH = pathlib.Path("data/data.csv")


def send_email(_message):
    """Send email with given email message"""
    try:
        with smtplib.SMTP(os.getenv("HOST"), os.getenv("PORT")) as server:

            print("SMTP server connecting...")
            server.starttls()
            print("SMTP server connected")

            print("SMTP loging...")
            server.login(os.getenv("EMAIL"), os.getenv("PASSWORD"))
            print("SMTP login succeeded")

            print("Sending email...")
            server.send_message(_message)
            print(
                f'[{_message["From"]}] - email sent successfully to "{_message["To"]}".'
            )
    except smtplib.SMTPAuthenticationError as error:
        print(f"SMTP login failed: {error}")
    except smtplib.SMTPServerDisconnected as error:
        print(f"SMTP server disconnected unexpectedly: {error}")
    except Exception as error:
        print(f"An unexpected error occurred: {error}")


data_sheet = DataSheet(DATA_PATH)
birthday_recipients = data_sheet.birthday_recipients

files = Attachments(ATTACHMENTS_DIR)
attachments = files.attachments

letters = Letters(LETTERS_DIR)
quotes = Quotes(QUOTES_PATH)

for recipient in birthday_recipients:
    quote = quotes.get_random_quote()
    letter = letters.get_random_letter()
    email_body = EmailBody(quote, letter, os.getenv("EMAIL"), recipient)

    custom_message = CustomMessage()
    custom_message.sender = os.getenv("EMAIL")
    custom_message.recipient = recipient["email"]
    custom_message.subject = DEFAULT_EMAIL_SUBJECT
    custom_message.attach_files(attachments)
    custom_message.attach_body(email_body.body)
    send_email(custom_message.message)
