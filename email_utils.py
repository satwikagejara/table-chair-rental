# Reads Gmail login info from environment variables so passwords stay out of GitHub.
import os
import smtplib
from email.message import EmailMessage


def send_booking_confirmation(recipient_email, booking):
    cleaned_recipient = (recipient_email or "").strip()
    if not cleaned_recipient:
        return False, "No email provided; booking saved without email confirmation."

    # Skip sending without failing the reservation if SMTP credentials are not configured locally.
    sender = os.environ.get("MAIL_SENDER", "").strip()
    app_password = os.environ.get("MAIL_APP_PASSWORD", "").strip()
    if not sender or not app_password:
        return False, "Email not sent (MAIL_SENDER or MAIL_APP_PASSWORD is not set)."

    msg = EmailMessage()
    msg["Subject"] = f"Booking Confirmed (#{booking['booking_id']}) - Table & Chairs Rental"
    msg["From"] = sender
    msg["To"] = cleaned_recipient
    msg.set_content(
        f"Hi {booking.get('customer_name') or 'Guest'},\n\n"
        f"Your reservation is confirmed.\n\n"
        f"Confirmation Code: {booking['booking_id']}\n"
        f"Item: {booking['item_name']}\n"
        f"Quantity: {booking['quantity']}\n"
        f"Event Date: {booking['event_date']}\n"
        f"Total: ${booking['total_price']:.2f}\n\n"
        f"Save your confirmation code ({booking['booking_id']}) if you need to cancel this booking later."
    )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10) as smtp:
            smtp.login(sender, app_password)
            smtp.send_message(msg)
        return True, f"Confirmation email sent to {cleaned_recipient}."
    except Exception as exc:
        return False, f"Booking saved, but email failed to send: {exc}"