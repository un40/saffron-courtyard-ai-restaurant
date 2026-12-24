import os
import uuid
import pandas as pd
from datetime import datetime
menu = {'chicken corn soup': 450, 'vegetable spring rolls': 550, 'dahi baray': 400, 'fish fingers': 950, 'chicken karahi': 1400, 'mutton karahi': 2600, 'chicken biryani': 550, 'daal makhani': 700, 'grilled chicken with vegetables': 1250, 'beef burger with fries': 900, 'vegetable alfredo pasta': 1100, 'chicken tikka': 500, 'seekh kebab': 900, 'malai boti': 950, 'tandoori roti': 40, 'garlic naan': 180, 'gulab jamun': 350, 'kheer': 300, 'chocolate brownie': 500, 'mint margarita': 350, 'lassi': 300, 'soft drink': 150, 'mineral water': 80}
delivery_areas = {'clifton': 100, 'dha': 150, 'saddar': 200, 'pechs': 250}

def calculate_delivery(address):

    address = address.lower().strip()

    for area, charges in delivery_areas.items():
        if area in address:
            return charges

    return None


def place_order(name, email, address, items, confirmed=False):

    if not name.strip() or not email.strip() or not address.strip():
        return "Please provide all customer details."

    if "@" not in email:
        return "Please enter a valid email."

    if not items:
        return "Please select at least one item."

    delivery_fee = calculate_delivery(address)

    if delivery_fee is None:
        return "Sorry, delivery is not available in this area."

    total = 0
    order_items = []

    for item, quantity in items.items():
        item = item.lower().strip()

        if item not in menu:
            return f"Sorry, {item} is not on our menu."

        if not isinstance(quantity, int) or not 1 <= quantity <= 20:
            return "Quantity must be between 1 and 20."

        total += menu[item] * quantity
        order_items.append(f"{item} x {quantity}")

    if total < 800:
        return "Minimum food order amount is Rs 800."

    grand_total = total + delivery_fee

    if not confirmed:
        return {
            "message": "Please confirm your order.",
            "items": ", ".join(order_items),
            "food_total": total,
            "delivery_fee": delivery_fee,
            "grand_total": grand_total
        }

    order_id = "ORD-" + uuid.uuid4().hex[:8].upper()

    order_data = {
        "order_id": order_id,
        "name": name,
        "email": email,
        "address": address,
        "items": ", ".join(order_items),
        "quantity": sum(items.values()),
        "food_total": total,
        "delivery_fee": delivery_fee,
        "total": grand_total,
        "status": "Confirmed",
        "created_at": datetime.now().isoformat()
    }

    file = "orders.csv"

    if os.path.exists(file):
        df = pd.read_csv(file)
        df = pd.concat([df, pd.DataFrame([order_data])],
                       ignore_index=True)
    else:
        df = pd.DataFrame([order_data])

    df.to_csv(file, index=False)

    return {
        "message": "Order confirmed and saved successfully!",
        "order_id": order_id,
        "food_total": total,
        "delivery_fee": delivery_fee,
        "grand_total": grand_total
    }



from datetime import datetime, timedelta
import uuid
def make_reservation(name, email, guests, date, time):

    if not name.strip() or not email.strip():
        return "Please provide your name and email."

    if "@" not in email:
        return "Please enter a valid email."

    if not isinstance(guests, int) or not 1 <= guests <= 10:
        return "Reservations are available for 1 to 10 guests."

    try:
        booking_time = datetime.strptime(
            date + " " + time,
            "%Y-%m-%d %H:%M"
        )
    except ValueError:
        return "Invalid date or time format."

    now = datetime.now()

    if booking_time <= now:
        return "Please select a future date and time."

    if booking_time > now + timedelta(days=30):
        return "Reservations can only be made 30 days in advance."

    reservation_id = "RES-" + uuid.uuid4().hex[:8].upper()

    reservation_data = {
        "reservation_id": reservation_id,
        "name": name,
        "email": email,
        "guests": guests,
        "date": date,
        "time": time,
        "status": "Confirmed"
    }

    file = "reservations.csv"

    if os.path.exists(file):
        df = pd.read_csv(file)
        df = pd.concat(
            [df, pd.DataFrame([reservation_data])],
            ignore_index=True
        )
    else:
        df = pd.DataFrame([reservation_data])

    df.to_csv(file, index=False)

    return {
        "message": "Reservation saved successfully!",
        "reservation_id": reservation_id,
        "guests": guests
    }


import uuid
def submit_complaint(order_id, name, complaint):

    if not order_id.strip() or not name.strip() or not complaint.strip():
        return "Please provide all complaint details."

    complaint_id = "CMP-" + uuid.uuid4().hex[:8].upper()

    complaint_data = {
        "complaint_id": complaint_id,
        "order_id": order_id,
        "name": name,
        "complaint": complaint,
        "status": "Pending"
    }

    file = "complaints.csv"

    if os.path.exists(file):
        df = pd.read_csv(file)
        df = pd.concat([df, pd.DataFrame([complaint_data])],
                       ignore_index=True)
    else:
        df = pd.DataFrame([complaint_data])

    df.to_csv(file, index=False)

    return {
        "message": "Complaint submitted successfully!",
        "complaint_id": complaint_id
    }


def check_order_status(order_id):

    if not os.path.exists("orders.csv"):
        return "No orders found."

    df = pd.read_csv("orders.csv")

    result = df[df["order_id"] == order_id]

    if result.empty:
        return "Order ID not found."

    return result[["order_id", "status", "total"]].to_dict(
        orient="records"
    )


def check_reservation_status(reservation_id):

    if not os.path.exists("reservations.csv"):
        return "No reservations found."

    df = pd.read_csv("reservations.csv")

    result = df[df["reservation_id"] == reservation_id]

    if result.empty:
        return "Reservation ID not found."

    return result.to_dict(orient="records")
