from flask import Flask, request, jsonify
from flask_cors import CORS
from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

ACCOUNT_SID     = os.environ.get("ACCOUNT_SID")
AUTH_TOKEN      = os.environ.get("AUTH_TOKEN")
TWILIO_WHATSAPP = "whatsapp:+14155238886"

@app.route("/send-sos", methods=["POST"])
def send_sos():
    data      = request.json
    contacts  = data.get("contacts", [])
    latitude  = data.get("latitude", "Unknown")
    longitude = data.get("longitude", "Unknown")
    user_name = data.get("userName", "Someone")

    maps_link = f"https://www.google.com/maps?q={latitude},{longitude}"

    message = (
        f"🚨 *SOS ALERT from {user_name}!*\n"
        f"{user_name} needs URGENT help!\n\n"
        f"📍 *Location:* {maps_link}\n\n"
        f"⏰ Please respond immediately!"
    )

    client = Client(ACCOUNT_SID, AUTH_TOKEN)
    sent = []

    for number in contacts:
        if number:
            try:
                client.messages.create(
                    body=message,
                    from_=TWILIO_WHATSAPP,
                    to=f"whatsapp:{number}"
                )
                sent.append(number)
            except Exception as e:
                print(f"Failed to send to {number}: {e}")

    return jsonify({
        "status": "success",
        "sent_to": sent
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)