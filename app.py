from flask import Flask, request, render_template_string
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

# --- CHANGE THESE 3 LINES ---
FROM_EMAIL = "youremail@gmail.com"
TO_EMAIL = "youremail@gmail.com"
APP_PASSWORD = "YOUR_GMAIL_APP_PASSWORD"
# ----------------------------

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>Phrase Submission</title>
</head>
<body style="font-family:Arial; max-width:600px; margin:40px;">
  <h2>Submit Your Message</h2>
  <form method="post">
    <input name="name" placeholder="Your name" required style="width:100%;padding:10px;"><br><br>
    <input name="email" placeholder="Your email" required style="width:100%;padding:10px;"><br><br>
    <textarea name="message" placeholder="Your phrase/message" rows="6" required style="width:100%;padding:10px;"></textarea><br><br>
    <button type="submit" style="padding:10px 14px;">Send</button>
  </form>
  {% if success %}
    <p style="color:green;">Message sent successfully ✅</p>
  {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        send_email(
            request.form["name"],
            request.form["email"],
            request.form["message"]
        )
        return render_template_string(HTML, success=True)
    return render_template_string(HTML, success=False)

def send_email(name, email, message):
    msg = EmailMessage()
    msg["Subject"] = "New Phrase Submission"
    msg["From"] = FROM_EMAIL
    msg["To"] = TO_EMAIL
    msg.set_content(f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}")

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(FROM_EMAIL, APP_PASSWORD)
        server.send_message(msg)

if __name__ == "__main__":
    app.run(debug=True)
