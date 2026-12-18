# ==========================================================
# mess_utils.py: মেসের হিসাবের module 🧮 (বোনাস ২)
# পাইথন মিশন ৪ (সপ্তাহ ৩): মেসের মিল ম্যানেজার
#
# এখানে শুধু "হিসাব করার" ফাংশন, কিছুই print হয় না।
# mission4_mess.py ফাইলটা `import mess_utils` লিখে এগুলো ব্যবহার করে।
# ==========================================================


# ---------- ১. মোট মিল ----------
def total_meals(members):
    # members হলো nested dict: {"রাফি": {"meals": 60, "deposit": 3000}, ...}
    total = 0
    for info in members.values():
        total += info["meals"]
    return total


# ---------- ২. মোট বাজার খরচ ----------
def total_bazar(bazar_list):
    # bazar_list হলো tuple-এর list: [("1 Dec", "রাফি", 2400), ...]
    total = 0
    for date, name, amount in bazar_list:   # tuple খুলে তিনটা ভেরিয়েবলে নিলাম
        total += amount
    return total


# ---------- ৩. মোট জমা ----------
def total_deposit(members):
    total = 0
    for info in members.values():
        total += info["deposit"]
    return total


# ---------- ৪. মিল রেট (শুধু return করে, print করে না) ----------
def meal_rate(members, bazar_list):
    meals = total_meals(members)
    # 0 দিয়ে ভাগ করলে ZeroDivisionError আসে, তাই আগেই আটকালাম
    if meals == 0:
        return 0
    return total_bazar(bazar_list) / meals


# ---------- ৫. একজনের খরচ আর ব্যালান্স ----------
def member_cost(meals, rate):
    return meals * rate


def balance(deposit, cost):
    # পজিটিভ = টাকা ফেরত পাবে, মাইনাস = টাকা দিতে হবে
    return deposit - cost


# ---------- ৬. (বোনাস ১) কে সবচেয়ে বেশি টাকার বাজার করেছে ----------
def top_bazar(bazar_list):
    # আগে প্রত্যেকের মোট বাজার একটা dict-এ যোগ করি
    per_person = {}
    for date, name, amount in bazar_list:
        per_person[name] = per_person.get(name, 0) + amount

    # সবচেয়ে বড় মান যার, তাকে খুঁজি
    top_name = ""
    top_amount = 0
    for name, amount in per_person.items():
        if amount > top_amount:
            top_name = name
            top_amount = amount
    return top_name, top_amount    # দুটো মান একসাথে (tuple) return
