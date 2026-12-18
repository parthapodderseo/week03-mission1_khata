# ==========================================================
# পাইথন মিশন ৪ (সপ্তাহ ৩): মেসের মিল ম্যানেজার 🍛
# Class 04 (Functions & Modules) + Class 05 (Data Structures)
#
# মাস শেষে কে কয়টা মিল খেল, কে কত জমা দিল, কে কত বাজার করল,
# আর কে টাকা ফেরত পাবে বা দেবে, সব হিসাব এই প্রোগ্রাম করে দেবে।
#
# নিয়ম:
#   মিল রেট  = মোট বাজার খরচ ÷ মোট মিল
#   খরচ      = মিল × মিল রেট
#   ব্যালান্স = জমা − খরচ  (+ হলে ফেরত পাবে, − হলে দিতে হবে)
# ==========================================================

import datetime        # আজকের তারিখ দেখানোর জন্য
import mess_utils      # বোনাস ২: হিসাবের ফাংশনগুলো আমার নিজের module-এ

# ---------- ০. তথ্য ----------
# মেম্বার: nested dict (প্রত্যেকের ভেতরে আরেকটা dict)
members = {
    "রাফি": {"meals": 0, "deposit": 0},
    "নিলয়": {"meals": 0, "deposit": 0},
    "সাকিব": {"meals": 0, "deposit": 0},
}

# বাজার: tuple-এর list, যেমন ("1 Dec", "রাফি", 2400)
bazar_list = []


# ---------- ১. সাহায্যকারী ফাংশন ----------
def ask_positive(question):
    # 0, মাইনাস বা লেখা দিলে আবার জিজ্ঞেস করবে
    while True:
        text = input(question)
        try:
            number = int(text)
        except ValueError:
            print("❌ শুধু সংখ্যা লিখুন।")
            continue
        if number <= 0:
            print("❌ 0 বা মাইনাস হবে না, আবার দিন।")
            continue
        return number


def ask_member():
    # নাম মেসে থাকলে নামটা return করে, না থাকলে None
    name = input("নাম: ").strip()
    if name not in members:
        print("❌ এই নামে মেসে কেউ নেই")
        return None
    return name


# ---------- ২. মিল যোগ ----------
def add_meal():
    name = ask_member()
    if name is None:
        return
    meals = ask_positive("কয়টা মিল? ")
    members[name]["meals"] += meals
    print(f"✅ {name}-এর {meals}টা মিল যোগ হলো (মোট {members[name]['meals']})")


# ---------- ৩. টাকা জমা ----------
def add_deposit():
    name = ask_member()
    if name is None:
        return
    amount = ask_positive("কত টাকা জমা? ")
    members[name]["deposit"] += amount
    print(f"✅ {name} ৳{amount:,} জমা দিল (মোট ৳{members[name]['deposit']:,})")


# ---------- ৪. বাজার খরচ ----------
def add_bazar():
    date = input("তারিখ (যেমন 1 Dec): ").strip()
    name = ask_member()
    if name is None:
        return
    amount = ask_positive("কত টাকার বাজার? ")
    bazar_list.append((date, name, amount))    # tuple বানিয়ে list-এ রাখলাম
    print(f"✅ {date}: {name} ৳{amount:,} এর বাজার করল")


# ---------- ৫. মিল রেট ----------
# meal_rate() রেট return করে, print করে না।
# এটা mess_utils.py তে আছে: mess_utils.meal_rate(members, bazar_list)


# ---------- ৬. মাসের হিসাব ----------
def report():
    # একটাও মিল না থাকলে crash না করে মেসেজ দেখাই
    if mess_utils.total_meals(members) == 0:
        print("⚠️ এখনো কোনো মিল যোগ হয়নি")
        return

    today = datetime.date.today()
    rate = mess_utils.meal_rate(members, bazar_list)

    print("\n" + "=" * 40)
    print(f"📅 তারিখ: {today.strftime('%d %B %Y')}")
    print("🍛 মেসের মাসিক হিসাব")
    print("=" * 40)
    print(f"মোট মিল: {mess_utils.total_meals(members)}")
    print(f"মোট বাজার ৳{mess_utils.total_bazar(bazar_list):,} | মিল রেট ৳{rate:.2f}")
    print("-" * 40)

    for name, info in members.items():
        cost = mess_utils.member_cost(info["meals"], rate)
        bal = mess_utils.balance(info["deposit"], cost)
        if bal >= 0:
            result = f"৳{bal:,.0f} ফেরত পাবে"
        else:
            result = f"৳{-bal:,.0f} দিতে হবে"     # মাইনাস চিহ্ন বাদ দিয়ে দেখালাম
        print(f"{name}: খরচ ৳{cost:,.0f} → {result}")

    print("-" * 40)
    fund = mess_utils.total_deposit(members) - mess_utils.total_bazar(bazar_list)
    if fund >= 0:
        print(f"💰 মেসের ফান্ডে বাকি আছে ৳{fund:,}")
    else:
        print(f"💰 মেসের ফান্ডে ঘাটতি ৳{-fund:,}")

    # বোনাস ১: সবচেয়ে বেশি বাজার
    if bazar_list:
        top_name, top_amount = mess_utils.top_bazar(bazar_list)
        print(f"🏆 সবচেয়ে বেশি বাজার করেছে: {top_name}, ৳{top_amount:,}")
    print("=" * 40 + "\n")


# ---------- ৭. মেনু (while loop) ----------
def main():
    while True:
        print("1. মিল যোগ")
        print("2. টাকা জমা")
        print("3. বাজার খরচ")
        print("4. মাসের হিসাব")
        print("5. বের হও")
        choice = input("কোনটা? ").strip()

        if choice == "1":
            add_meal()
        elif choice == "2":
            add_deposit()
        elif choice == "3":
            add_bazar()
        elif choice == "4":
            report()
        elif choice == "5":
            print("আল্লাহ হাফেজ 👋")
            break
        else:
            print("❌ 1 থেকে 5 এর মধ্যে একটা দিন")


# সরাসরি চালালে মেনু শুরু হবে (import করলে হবে না)
if __name__ == "__main__":
    main()
