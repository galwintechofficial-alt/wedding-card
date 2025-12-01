import os
import sqlite3
from datetime import datetime, timedelta
import qrcode

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ---------------- CONFIG ----------------
GROOM_NAME = "Ranjith Kumar"
BRIDE_NAME = "Abirami"
WEDDING_DATE = datetime(2026, 01, 21)

# Live available: 1 day before wedding, till wedding day night
LIVE_START = WEDDING_DATE - timedelta(days=1)
LIVE_END = WEDDING_DATE.replace(hour=23, minute=59)

# Your real UPI ID – CHANGE THIS
HOST_UPI_ID = "rrr11072000-1@okicici"
HOST_NAME_FOR_UPI = "Wedding Dominic Ranjith Kumar & Abirami"

BASE_URL = os.environ.get("BASE_URL", "https://yourdomain.com")

# ------------- QR GENERATION ------------

def generate_qr_for_invite():
    """QR for invitation – opens main portal"""
    url = BASE_URL  # home page
    img = qrcode.make(url)
    os.makedirs("static", exist_ok=True)
    img.save("static/invite_qr.png")

def generate_qr_for_upi(upi_url):
    """Generate QR for payment"""
    img = qrcode.make(upi_url)
    os.makedirs("static", exist_ok=True)
    img.save("static/upi_payment_qr.png")

# Generate QR at startup
generate_qr_for_invite()

# ------------- DATABASE SETUP ------------
if not os.path.exists("database"):
    os.makedirs("database", exist_ok=True)

if not os.path.exists("database/payments.db"):
    conn = sqlite3.connect("database/payments.db")
    c = conn.cursor()
    c.execute(
        "CREATE TABLE payments(name TEXT, side TEXT, amount INTEGER, time TEXT)"
    )
    conn.commit()
    conn.close()

# ---------------- ROUTES -----------------


@app.route("/")
def home():
    return render_template(
        "index.html",
        groom=GROOM_NAME,
        bride=BRIDE_NAME,
        wedding_date=WEDDING_DATE.strftime("%d %B %Y"),
    )


@app.route("/pay", methods=["GET", "POST"])
def pay():
    if request.method == "POST":
        name = request.form["name"]
        side = request.form["side"]
        amount = request.form["amount"]

        # store in DB
        conn = sqlite3.connect("database/payments.db")
        c = conn.cursor()
        c.execute(
            "INSERT INTO payments VALUES(?,?,?,?)",
            (
                name,
                side,
                amount,
                datetime.now().strftime("%d-%m-%Y %H:%M"),
            ),
        )
        conn.commit()
        conn.close()

        # Build UPI deeplink
        upi_url = (
            "upi://pay?"
            f"pa={HOST_UPI_ID}&"
            f"pn={HOST_NAME_FOR_UPI}&"
            f"am={amount}&"
            "cu=INR"
        )

        # Generate QR for this payment link
        generate_qr_for_upi(upi_url)

        return render_template(
            "success.html",
            name=name,
            side=side,
            amount=amount,
            upi_url=upi_url,
        )

    return render_template("pay.html", groom=GROOM_NAME, bride=BRIDE_NAME)


@app.route("/live")
def live():
    now = datetime.now()
    available = True

    # Put your REAL YouTube live video ID / channel ID
    youtube_live_embed = "https://www.youtube.com/embed/live_stream?channel=UsGzfF8dpJXFCnzn"

    return render_template(
        "live.html",
        available=available,
        start=LIVE_START,
        end=LIVE_END,
        youtube_live_embed=youtube_live_embed,
        groom=GROOM_NAME,
        bride=BRIDE_NAME,
    )


@app.route("/camera")
def camera_panel():
    # Simple cameraman panel – they open this in mobile browser and go to YouTube Live Studio
    return render_template("camera.html")


if __name__ == "__main__":
    # For local development
    app.run(debug=True, host="0.0.0.0", port=5000)
