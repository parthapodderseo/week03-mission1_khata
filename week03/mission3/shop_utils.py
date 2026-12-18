# ==========================================================
# shop_utils.py: আমার নিজের বানানো module 🛠️
# পাইথন মিশন ৩ (সপ্তাহ ৩): অনলাইন পেজের সেলস রিপোর্ট
#
# এখানে শুধু "হিসাব করার" ফাংশন রাখা আছে, কিছু print হয় না।
# report.py ফাইলটা `import shop_utils` লিখে এগুলো ব্যবহার করে।
# ==========================================================

# ঢাকার ডেলিভারি চার্জ, আর ঢাকার বাইরের সব জেলার চার্জ (টাকা)
DHAKA_DELIVERY = 60
OUTSIDE_DELIVERY = 120

# বোনাস: এত টাকা বা তার বেশি অর্ডারে ডেলিভারি ফ্রি
FREE_DELIVERY_FROM = 1500


# ---------- ১. একটা অর্ডারের পণ্যের দাম ----------
def order_total(order):
    # order হলো একটা dict, আর order["items"] হলো একটা list,
    # যার প্রতিটা জিনিস আবার একটা dict (name, price, qty)
    total = 0
    for item in order["items"]:
        total += item["price"] * item["qty"]   # দাম × কয়টা
    return total


# ---------- ২. ডেলিভারি চার্জ ----------
def delivery_charge(district):
    if district == "Dhaka":
        return DHAKA_DELIVERY
    return OUTSIDE_DELIVERY   # ঢাকার বাইরে সব জেলা


# ---------- ৩. (বোনাস) ফ্রি ডেলিভারিসহ চার্জ ----------
def delivery_charge_with_offer(district, amount):
    # পণ্যের দাম ৳১,৫০০ বা বেশি হলে ডেলিভারি ফ্রি (০ টাকা)
    if amount >= FREE_DELIVERY_FROM:
        return 0
    # না হলে আগের সাধারণ নিয়ম, তাই ২ নম্বর ফাংশনটাই আবার ব্যবহার করলাম
    return delivery_charge(district)
