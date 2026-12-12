from fastapi import FastAPI
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List



conf = ConnectionConfig(
    MAIL_USERNAME = "pp5919718@gmail.com",
    MAIL_PASSWORD = "dqgn jibh iynp idhi",
    MAIL_FROM = "pp5919718@gmail.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="Aakash Learning",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)

app = FastAPI()

async def send_email(emails:List[str]) :
    html = """<p>Hi thanks for registration our team will connect with you soon !..</p> """

    message = MessageSchema(
        subject="Regestration confirmation",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    print({"message":"email has been sent"})