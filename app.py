import streamlit as st
from backend import place_order, make_reservation, submit_complaint, check_order_status, check_reservation_status

st.set_page_config(page_title="Saffron Courtyard", page_icon="🍽️")

st.title("🍽️ Saffron Courtyard")
st.subheader("AI Restaurant Assistant")
st.write("Welcome! How can I help you today?")

menu = {
    "Chicken Corn Soup": 450,
    "Vegetable Spring Rolls (6)": 550,
    "Dahi Baray": 400,
    "Fish Fingers (8)": 950,
    "Chicken Karahi (Half)": 1400,
    "Mutton Karahi (Half)": 2600,
    "Chicken Biryani (Single)": 550,
    "Daal Makhani": 700,
    "Grilled Chicken with Vegetables": 1250,
    "Beef Burger with Fries": 900,
    "Vegetable Alfredo Pasta": 1100,
    "Chicken Tikka (Quarter)": 500,
    "Seekh Kebab (4)": 900,
    "Malai Boti (8 pieces)": 950,
    "Tandoori Roti": 40,
    "Garlic Naan": 180,
    "Gulab Jamun (4)": 350,
    "Kheer": 300,
    "Chocolate Brownie": 500,
    "Mint Margarita": 350,
    "Sweet or Salted Lassi": 300,
    "Soft Drink (345 ml)": 150,
    "Mineral Water (500 ml)": 80
}

choice = st.selectbox(
    "Choose a service:",
    [
        "Menu & Prices",
        "Place an Order",
        "Make a Reservation",
        "Submit a Complaint",
        "Check Order Status",
        "Check Reservation Status"
    ]
)

if choice == "Menu & Prices":
    st.subheader("Our Complete Menu")
    for item, price in menu.items():
        st.write(f"{item} — Rs. {price}")

elif choice == "Place an Order":
    st.subheader("Place Your Order")

    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    address = st.text_input("Delivery Address")

    selected_items = st.multiselect(
        "Select Food Items",
        list(menu.keys())
    )

    items_dict = {}

    for item in selected_items:
        quantity = st.number_input(
            f"Quantity of {item}",
            min_value=1,
            max_value=20,
            value=1,
            key=f"qty_{item}"
        )
        items_dict[item] = int(quantity)

    if st.button("Review Order"):
        if not name.strip() or not email.strip() or not address.strip() or not items_dict:
            st.error("Please fill all details and select food items.")
        else:
            result = place_order(
                name,
                email,
                address,
                items_dict,
                confirmed=False
            )

            st.session_state["order_preview"] = result
            st.session_state["order_details"] = {
                "name": name,
                "email": email,
                "address": address,
                "items_dict": items_dict
            }

    if "order_preview" in st.session_state:
        st.subheader("Order Review")
        st.write(st.session_state["order_preview"])

        if st.button("Confirm Order"):
            details = st.session_state["order_details"]

            result = place_order(
                details["name"],
                details["email"],
                details["address"],
                details["items_dict"],
                confirmed=True
            )

            st.write(result)

            if isinstance(result, dict) and result.get("reservation_id") is None:
                st.success("Order request processed successfully!")

            st.session_state.pop("order_preview", None)
            st.session_state.pop("order_details", None)


elif choice == "Make a Reservation":
    st.subheader("Make a Reservation")

    name = st.text_input("Your Name")
    email = st.text_input("Email")
    guests = st.number_input("Number of Guests", min_value=1, max_value=10, step=1)
    date = st.date_input("Reservation Date")
    time = st.time_input("Reservation Time")

    if st.button("Confirm Reservation"):
        result = make_reservation(
            name, email, int(guests),
            date.strftime("%Y-%m-%d"),
            time.strftime("%H:%M")
        )
        if isinstance(result, dict):
            st.success(result["message"])
            st.write("Reservation ID:", result["reservation_id"])
        else:
            st.error(result)


elif choice == "Submit a Complaint":
    st.subheader("Submit a Complaint")

    order_id = st.text_input("Order ID")
    name = st.text_input("Your Name")
    complaint = st.text_area("Describe Your Complaint")

    if st.button("Submit Complaint"):
        result = submit_complaint(order_id, name, complaint)

        if isinstance(result, dict):
            st.success(result["message"])
            st.write("Complaint ID:", result["complaint_id"])
        else:
            st.error(result)


elif choice == "Check Order Status":
    st.subheader("Check Your Order Status")

    order_id = st.text_input("Enter Your Order ID")

    if st.button("Check Order"):
        if not order_id.strip():
            st.error("Please enter your Order ID.")
        else:
            result = check_order_status(order_id.strip())

            if isinstance(result, list):
                for order in result:
                    st.success("Order found!")
                    st.write("Order ID:", order["order_id"])
                    st.write("Status:", order["status"])
                    st.write("Total: Rs.", order["total"])
            else:
                st.error(result)


elif choice == "Check Reservation Status":
    st.subheader("Check Reservation Status")

    reservation_id = st.text_input("Enter Your Reservation ID")

    if st.button("Check Reservation"):
        if not reservation_id.strip():
            st.error("Please enter your Reservation ID.")
        else:
            result = check_reservation_status(reservation_id.strip())

            if isinstance(result, list):
                if result:
                    st.success("Reservation found!")
                    for reservation in result:
                        st.write("Reservation ID:", reservation["reservation_id"])
                        st.write("Name:", reservation["name"])
                        st.write("Guests:", reservation["guests"])
                        st.write("Date:", reservation["date"])
                        st.write("Time:", reservation["time"])
                        st.write("Status:", reservation["status"])
                        if "table_number" in reservation:
                            st.write("Table Number:", reservation["table_number"])
                else:
                    st.error("Reservation not found.")
            else:
                st.error(result)

else:
    st.info("This service will be connected next.")




