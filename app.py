from flask import Flask, render_template, request
import email_utils
import storage

app = Flask(__name__)


@app.route("/")
@app.route("/catalog")
def catalog():
    items = storage.load_inventory()
    bookings = storage.load_bookings()
    return render_template("catalog.html", items=items, bookings=bookings)


@app.route("/book", methods=["POST"])
def book():
    item_id = request.form.get("item_id", "").strip()
    event_date = request.form.get("event_date", "").strip()
    customer_name = request.form.get("customer_name", "").strip()
    customer_email = request.form.get("customer_email", "").strip()

    try:
        quantity = int(request.form.get("quantity", "0"))
    except ValueError:
        quantity = 0

    email_status = None
    if not event_date:
        booking = None
        error = "Please choose an event date."
    else:
        booking, error = storage.create_booking(item_id, event_date, quantity, customer_name)
        # Only send the email if the booking was actually created.
        if booking:
            _, email_status = email_utils.send_booking_confirmation(customer_email, booking)

    # Reload inventory and bookings so the rendered page reflects the latest saved state.
    items = storage.load_inventory()
    bookings = storage.load_bookings()
    return render_template(
        "catalog.html",
        items=items,
        bookings=bookings,
        booking=booking,
        email_status=email_status,
        error=error,
    )


@app.route("/cancel", methods=["POST"])
def cancel():
    booking_id = request.form.get("booking_id", "").strip()
    confirm_booking_id = request.form.get("confirm_booking_id", "").strip()
    cancelled, error = storage.cancel_booking(booking_id, confirm_booking_id)

    items = storage.load_inventory()
    bookings = storage.load_bookings()
    return render_template(
        "catalog.html",
        items=items,
        bookings=bookings,
        cancelled=cancelled,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True)