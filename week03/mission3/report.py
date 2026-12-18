# ==========================================================
# পাইথন মিশন ৩ (সপ্তাহ ৩): অনলাইন পেজের সেলস রিপোর্ট 📦
# Class 04 (Functions & Modules) + Class 05 (Data Structures)
#
# একটা ফেসবুক পেজ টি-শার্ট, পাঞ্জাবি আর ক্যাপ বিক্রি করে।
# মাস শেষে মালিক জানতে চান:
#   - কোন পণ্য সবচেয়ে বেশি বিক্রি হচ্ছে
#   - কোন জেলা থেকে সবচেয়ে বেশি অর্ডার আসছে
#   - সেরা কাস্টমার কে
# ডেটা nested: list-এর ভেতরে dict, আর সেই dict-এর ভেতরে আবার list।
#
# চালানোর নিয়ম: shop_utils.py আর report.py একই ফোল্ডারে রেখে
#   python report.py
# ==========================================================

import shop_utils   # নিজের বানানো module

# ---------- ০. অর্ডারের ডেটা (মিশনে যেভাবে দেওয়া, হুবহু) ----------
orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},
    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},
    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]},
]


# ---------- ১. প্রতিটা অর্ডারের হিসাব ----------
print("=" * 50)
print("১. প্রতিটা অর্ডারের হিসাব")
print("=" * 50)

total_sales = 0      # সব অর্ডারের পণ্যের দাম যোগ হবে এখানে
total_delivery = 0   # সব অর্ডারের ডেলিভারি চার্জ যোগ হবে এখানে

for order in orders:
    products = shop_utils.order_total(order)              # module থেকে ফাংশন
    delivery = shop_utils.delivery_charge(order["district"])
    total = products + delivery

    total_sales += products
    total_delivery += delivery

    # :, দিলে 1320 কে 1,320 এভাবে কমা দিয়ে দেখায়
    print(f"#{order['id']} ({order['customer']}, {order['district']}): "
          f"পণ্য ৳{products:,} + ডেলিভারি ৳{delivery} = মোট ৳{total:,}")


# ---------- ২. মোট বিক্রি, ডেলিভারি আর মোট আদায় ----------
print()
print("=" * 50)
print("২. মোট হিসাব")
print("=" * 50)
print(f"মোট বিক্রি ৳{total_sales:,} + ডেলিভারি ৳{total_delivery:,} "
      f"= মোট আদায় ৳{total_sales + total_delivery:,}")


# ---------- ৩. পণ্য অনুযায়ী বিক্রি (dict দিয়ে) ----------
# কাঠামো: {"T-shirt": {"qty": 7, "amount": 2450}, ...}
product_sales = {}   # খালি dict দিয়ে শুরু

for order in orders:              # বাইরের লুপ: প্রতিটা অর্ডার
    for item in order["items"]:   # ভেতরের লুপ: অর্ডারের প্রতিটা পণ্য
        name = item["name"]
        # এই পণ্য প্রথমবার পেলে dict-এ ০ দিয়ে একটা জায়গা বানাই
        if name not in product_sales:
            product_sales[name] = {"qty": 0, "amount": 0}
        product_sales[name]["qty"] += item["qty"]
        product_sales[name]["amount"] += item["price"] * item["qty"]

print()
print("=" * 50)
print("৩. পণ্য অনুযায়ী বিক্রি (বেশি থেকে কম টাকা)")
print("=" * 50)

# ⭐ বোনাস ২: sorted() দিয়ে বেশি টাকা থেকে কম টাকায় সাজানো
#   product_sales.items() দেয় (নাম, তথ্য) জোড়া
#   key=lambda p: p[1]["amount"] মানে "টাকার পরিমাণ দেখে সাজাও"
#   reverse=True মানে বড় থেকে ছোট
sorted_products = sorted(product_sales.items(),
                         key=lambda p: p[1]["amount"],
                         reverse=True)

for name, info in sorted_products:
    print(f"{name}: {info['qty']} পিস (৳{info['amount']:,})")


# ---------- ৪. জেলা অনুযায়ী বিক্রি ----------
district_sales = {}
for order in orders:
    district = order["district"]
    # .get(district, 0): জেলাটা আগে না থাকলে ০ ধরে নেয়
    district_sales[district] = district_sales.get(district, 0) + shop_utils.order_total(order)

print()
print("=" * 50)
print("৪. জেলা অনুযায়ী বিক্রি")
print("=" * 50)
for district, amount in sorted(district_sales.items(),
                               key=lambda d: d[1], reverse=True):
    print(f"{district}: ৳{amount:,}")

# max() কে key=district_sales.get দিলে, যে জেলার টাকা সবচেয়ে বেশি সেটা দেয়
best_district = max(district_sales, key=district_sales.get)
print(f"সবচেয়ে বেশি বিক্রি → {best_district} (৳{district_sales[best_district]:,})")


# ---------- ৫. সেরা কাস্টমার ----------
customer_spent = {}
for order in orders:
    name = order["customer"]
    customer_spent[name] = customer_spent.get(name, 0) + shop_utils.order_total(order)

best_customer = max(customer_spent, key=customer_spent.get)

print()
print("=" * 50)
print("৫. সেরা কাস্টমার")
print("=" * 50)
print(f"সেরা কাস্টমার → {best_customer} (৳{customer_spent[best_customer]:,})")


# ---------- ৬. সবচেয়ে বড় অর্ডার ----------
# এখানে শুধু পণ্যের দাম দেখে তুলনা করছি (ডেলিভারি বাদে)
biggest = max(orders, key=shop_utils.order_total)

print()
print("=" * 50)
print("৬. সবচেয়ে বড় অর্ডার (পণ্যের দাম অনুযায়ী)")
print("=" * 50)
print(f"সবচেয়ে বড় অর্ডার → #{biggest['id']} (৳{shop_utils.order_total(biggest):,})")


# ---------- ৭. কয়টা আলাদা জেলা (set দিয়ে) ----------
# set-এ একই জিনিস দুবার থাকে না, তাই Dhaka দুবার এলেও একবারই গোনা হবে
districts = set()
for order in orders:
    districts.add(order["district"])

print()
print("=" * 50)
print("৭. আলাদা জেলা")
print("=" * 50)
print(f"আলাদা জেলা → {len(districts)} টা: {', '.join(sorted(districts))}")


# ---------- ⭐ বোনাস ১: ৳১,৫০০ বা বেশি হলে ফ্রি ডেলিভারি ----------
offer_delivery = 0
for order in orders:
    products = shop_utils.order_total(order)
    offer_delivery += shop_utils.delivery_charge_with_offer(order["district"], products)

print()
print("=" * 50)
print("⭐ বোনাস: ৳১,৫০০+ অর্ডারে ফ্রি ডেলিভারি")
print("=" * 50)
print(f"ডেলিভারি চার্জ ৳{offer_delivery:,}, মোট আদায় ৳{total_sales + offer_delivery:,}")
