import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from datetime import datetime

SENDER_EMAIL = "havocsabari123@gmail.com"
SENDER_PASSWORD = "jwcegprzlqmjgpjf"
RECEIVER_EMAIL = "sabarisanjai143@gmail.com"

def send_email_alert(person, location):
    name = person[1] if len(person) > 1 else "Unknown"
    age = person[2] if len(person) > 2 else "Unknown"
    gender = person[3] if len(person) > 3 else "Unknown"
    last_seen = person[5] if len(person) > 5 else "Unknown"
    city = person[6] if len(person) > 6 else "Unknown"
    photo_path = person[9] if len(person) > 9 else None
    time_now = datetime.now().strftime("%H:%M:%S")

    subject = "🚨 Missing Person Detected"

    body = f"""
ALERT: Missing person detected

Name: {name}
Age: {age}
Gender: {gender}
City: {city}
Last Seen: {last_seen}

Location Detected: {location}
Time: {time_now}
"""
    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

# attach photo
    try:
        with open(photo_path, "rb") as img:
            msg.attach(MIMEImage(img.read()))
    except:
        pass

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login(SENDER_EMAIL, SENDER_PASSWORD)
    server.send_message(msg)

    server.quit()
from datetime import datetime


def generate_alert_message(name, location):

    time_now = datetime.now().strftime("%H:%M:%S")

    message = f"""
ALERT: Missing person detected

Name: {name}
Location: {location}
Time: {time_now}
"""

    return message