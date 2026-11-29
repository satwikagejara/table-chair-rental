# Table & Chairs Rental Marketplace

A centralized web platform that connects event organizers with local party rental providers to check live equipment inventory, make reservations, and receive booking confirmations.

## The Problem

Planning events and private parties often involves delays when trying to reserve tables and chairs across multiple vendors. Organizers lack a centralized marketplace to instantly verify real-time availability and coordinate delivery without manual requests.

## How It Works

The platform acts as a bridge between event planners and rental inventories through a Flask web interface:

1. Users browse available tables and chairs along with vendor names, daily pricing, and current stock counts.
2. Submitting a booking checks available inventory for the selected event date, creates a reservation with a unique confirmation code, and updates persisted booking records.
3. When an email address is provided on a valid booking, the app sends a booking confirmation email (or reports email status if mail credentials are not configured).
4. Users can also cancel an existing reservation using its confirmation code to release stock back into the pool.

![System diagram](system-diagram.drawio.png)

## Tech Stack

- **Language:** Python (standard library includes `os`, `smtplib`, and `email.message` for confirmation emails)
- **Web Framework:** Flask
- **Frontend:** HTML, CSS (Tailwind framework), and JavaScript
- **Data Storage:** Local JSON files (`data/inventory.json` and `data/bookings.json`), with initial inventory seeded from sample table and chair listings and loaded/initialized on startup
- **Version Control:** Git & GitHub

## Setup & Running Locally

1. Clone the repository and move into the project folder:

```bash
git clone https://github.com/satwikagejara/table-chair-rental.git
cd table-chair-rental
```

2. Install Flask:

```bash
pip install flask
```

3. (Optional) Set environment variables to enable live confirmation emails via SMTP:

```bash
export MAIL_SENDER="your-email@gmail.com"
export MAIL_APP_PASSWORD="your-app-password"
```

4. Run the Flask server:

```bash
python app.py
```

5. Open http://127.0.0.1:5000 in your browser.

### Example Input & Output

- Example Input: Select Black Padded Folding Chair, set Event Date to 2026-11-29, Quantity to 150, Your Name to Satwi, and Email to satwika.gejara@gmail.com, then click Book Now. (will replace with gif from video)
- Example Output: Displays a booking confirmation banner with a confirmation code (such as #ef4fa2eb), updates data/bookings.json and remaining available stock, and displays the confirmation email status. (will replace with photo/gif from video)

## Roadmap

- [x] Core Catalog & Inventory View: Display chairs and tables with vendor info, daily rates, and stock counts.
- [x] Date-Aware Booking & Persistence: Validate requested quantities against available stock for a given date and save reservations to data/bookings.json.
- [x] Reservation Cancellation & Stock Release: Cancel bookings by confirmation code and return reserved quantities to available stock.
- [x] Booking Confirmation Emails: Send confirmation emails upon reservation using smtplib / EmailMessage and MAIL_SENDER / MAIL_APP_PASSWORD.
- [ ] Cancellation & Delivery Reminder Emails: Send automated cancellation notices when a booking is cancelled and pre-event delivery reminders.
- [ ] Input & Date Validation Polish: Add stricter date checks (such as blocking past dates) and clearer error/status states across forms.
- [ ] Vendor Dashboard: Add a dedicated login/management view for rental businesses to add or edit their own inventory.
- [ ] Reviews & Ratings: Allow event organizers to rate and review rental providers after completed events.

## Demo

- Video Walkthrough: 
