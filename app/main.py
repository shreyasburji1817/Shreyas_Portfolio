import os
import smtplib
from pathlib import Path
from email.message import EmailMessage

from dotenv import load_dotenv
from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_APP_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")

app = FastAPI(
    title="Shreyas Portfolio",
    description="Personal Developer Portfolio",
    version="1.0.0"
)

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static"
)


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/contact")
def contact_form(
    name: str = Form(...),
    email: str = Form(...),
    subject: str = Form(...),
    message: str = Form(...)
):

    if not EMAIL_ADDRESS or not EMAIL_APP_PASSWORD:
        raise HTTPException(
            status_code=500,
            detail="Email configuration is missing."
        )

    try:
        email_message = EmailMessage()

        email_message["From"] = EMAIL_ADDRESS
        email_message["To"] = EMAIL_ADDRESS
        email_message["Reply-To"] = email
        email_message["Subject"] = f"Portfolio Contact: {subject}"

        email_message.set_content(
            f"""
New message received from your portfolio!

Name: {name}
Email: {email}
Subject: {subject}

Message:
{message}
"""
        )

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_APP_PASSWORD)
            smtp.send_message(email_message)

        return {
            "success": True,
            "message": "Your message has been sent successfully!"
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to send your message. Please try again later."
        )