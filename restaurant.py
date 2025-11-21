# ---------------------------------------------
# PYTHON RESTAURANT BILLING SYSTEM
# ---------------------------------------------

menu = {
    'pasta': 40,
    'samosa': 50,
    'tea': 10,
    'coffee': 50,
    'pizza': 120,
    'burger': 80,
}

print("\n🍽️ Welcome to PYTHON Restaurant!")
print("--------------------------------------------------")
for item, price in menu.items():
    print(f"{item.title():10} : Rs {price}")
print("--------------------------------------------------")

order_list = []   # Store items, qty, total price
order_total = 0   


# -------------------------------
# ORDER LOOP
# -------------------------------
while True:
    item = input("\nEnter item name (or type 'no' to finish): ").casefold()

    if item in ["no", "exit"]:
        break

    if item not in menu:
        print(f"❌ '{item}' is not available!")
        continue

    # Quantity input
    try:
        qty = int(input(f"How many {item.title()} do you want? "))
        if qty <= 0:
            print("⚠ Quantity must be greater than 0!")
            continue
    except ValueError:
        print("⚠ Please enter a valid number for quantity!")
        continue

    # Calculate cost
    price = menu[item] * qty
    order_total += price

    # Save in list for bill
    order_list.append([item.title(), qty, menu[item], price])

    print(f"✅ Added {qty} x {item.title()}  →  Rs {price}")


# -------------------------------
# DISCOUNT & GST CALCULATION
# -------------------------------
print("\n--------------------------------------------------")

# Discount (10% if total above 300)
discount = 0
if order_total >= 300:
    discount = order_total * 0.10
    print(f"💸 You got 10% discount = Rs {discount:.2f}")

# GST (5%)
gst = (order_total - discount) * 0.05
print(f"🧾 GST (5%) = Rs {gst:.2f}")

# Final Amount
final_amount = (order_total - discount) + gst


# -------------------------------
# FINAL BILL RECEIPT
# -------------------------------
print("\n============= 🧾 FINAL BILL =============")
print(f"{'Item':10} {'Qty':5} {'Rate':7} {'Total'}")
print("-----------------------------------------")

for item, qty, rate, total in order_list:
    print(f"{item:10} {qty:<5} Rs{rate:<6} Rs{total}")

print("-----------------------------------------")
print(f"Subtotal           : Rs {order_total}")
print(f"Discount Applied   : Rs {discount:.2f}")
print(f"GST (5%)           : Rs {gst:.2f}")
print("-----------------------------------------")
print(f"💰 Final Amount     : Rs {final_amount:.2f}")
print("=========================================")
print("🤗 Enjoy your meal!")
print("🙏 Thank you for visiting PYTHON Restaurant!")
print("=========================================\n")
