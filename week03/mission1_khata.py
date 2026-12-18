# ==========================================================
# পাইথন মিশন ১ (সপ্তাহ ৩): মুদি দোকানের বাকির খাতা 📒
# Class 04 (Functions & Modules) + Class 05 (Data Structures)
#
# পুরো খাতা একটা dict:  key = কাস্টমারের নাম, value = কত টাকা বাকি
# নিয়ম: শুধু report() ফাংশনের ভেতর print আছে,
#       বাকি সব ফাংশন শুধু return করে।
# ==========================================================

# এরর মেসেজটা একবার লিখে রাখলাম, যাতে সব জায়গায় একই লেখা যায়
ERROR_MSG = "টাকার পরিমাণ ০-এর বেশি হতে হবে"


# ---------- ১. বাকি যোগ করা ----------
def add_due(khata, name, amount):
    # টাকা ০ বা মাইনাস হলে এরর মেসেজ ফেরত দেবে
    if amount <= 0:
        return ERROR_MSG

    # নাম আগে থেকে থাকলে আগের বাকির সাথে যোগ হবে
    if name in khata:
        khata[name] = khata[name] + amount
    # না থাকলে নতুন নাম হিসেবে খাতায় উঠবে
    else:
        khata[name] = amount

    # এখন তার মোট বাকি কত, সেটা ফেরত দিচ্ছি
    return khata[name]


# ---------- ২. বাকি শোধ করা ----------
# amount=None হলো default parameter: amount না দিলে পুরো বাকি শোধ ধরা হবে
def pay(khata, name, amount=None):
    # নামটা খাতায় না থাকলে None ফেরত
    if name not in khata:
        return None

    # amount না দিলে পুরো বাকিটাই শোধ
    if amount is None:
        amount = khata[name]

    # টাকা ০ বা মাইনাস হলে এরর মেসেজ
    if amount <= 0:
        return ERROR_MSG

    # ফেরত দেওয়ার টাকা (শুরুতে ০ ধরলাম)
    change = 0

    # বাকির চেয়ে বেশি দিলে, বাড়তি টাকা ফেরত দিতে হবে
    if amount > khata[name]:
        change = amount - khata[name]
        khata[name] = 0
    else:
        khata[name] = khata[name] - amount

    # বাকি ০ হয়ে গেলে নামটা খাতা থেকে মুছে দিই
    if khata[name] == 0:
        del khata[name]

    return change


# ---------- ৩. সবার মোট বাকি ----------
def total_due(khata):
    return sum(khata.values())


# ---------- ৪. সবচেয়ে বেশি বাকি কার ----------
def top_debtor(khata):
    # খাতা খালি হলে কেউ নেই
    if len(khata) == 0:
        return None

    top_name = None
    top_amount = 0
    for name, amount in khata.items():
        if amount > top_amount:
            top_name = name
            top_amount = amount

    # tuple আকারে ফেরত, যেমন ("করিম", 1200)
    return (top_name, top_amount)


# ---------- ৫. সুন্দর করে রিপোর্ট প্রিন্ট (একমাত্র print এখানে) ----------
def report(khata):
    print("=" * 30)
    print("📒  মামার বাকির খাতা")
    print("=" * 30)
    if len(khata) == 0:
        print("খাতা খালি, কারো কোনো বাকি নেই 🎉")
    else:
        for name, amount in khata.items():
            print(f"{name:<10} ৳{amount:>6}")
    print("-" * 30)
    print(f"{'মোট বাকি':<10} ৳{total_due(khata):>6}")
    print("=" * 30)


# ---------- ⭐ বোনাস: এক কলে অনেক বাকি যোগ ----------
# *entries মানে যত খুশি (নাম, টাকা) tuple পাঠানো যাবে
def add_many(khata, *entries):
    results = []
    for name, amount in entries:
        results.append(add_due(khata, name, amount))
    # প্রত্যেকটা যোগের ফলাফল list আকারে ফেরত
    return results


# ==========================================================
# টেস্ট: মিশনে যেই ক্রম দেওয়া আছে, সেই ক্রমে চালাচ্ছি
# (এটা কোনো function না, তাই এখানে print করা যাবে)
# ==========================================================
if __name__ == "__main__":
    khata = {}

    # টেস্ট ১: বাকি যোগ
    print("টেস্ট ১: add_due")
    add_due(khata, "রহিম", 500)
    add_due(khata, "করিম", 1200)
    add_due(khata, "রহিম", 300)
    add_due(khata, "সুমি", 450)
    print("খাতা:", khata)
    print(f"মোট বাকি: ৳{total_due(khata)}")
    print("সবচেয়ে বেশি:", top_debtor(khata))
    report(khata)

    # টেস্ট ২: করিম 700 দিল
    print("\nটেস্ট ২: pay করিম 700")
    change = pay(khata, "করিম", 700)
    print(f"ফেরত: {change}, করিমের বাকি: {khata['করিম']}")

    # টেস্ট ৩: সুমি পুরো শোধ (amount ছাড়া)
    print("\nটেস্ট ৩: pay সুমি (amount ছাড়া)")
    change = pay(khata, "সুমি")
    print(f"ফেরত: {change}, সুমি খাতায় আছে? {'সুমি' in khata}")

    # টেস্ট ৪: রহিম 1000 দিল (বাকি ছিল 800)
    print("\nটেস্ট ৪: pay রহিম 1000")
    change = pay(khata, "রহিম", 1000)
    print(f"ফেরত: ৳{change}, রহিম খাতায় আছে? {'রহিম' in khata}")

    # টেস্ট ৫: এখন খাতার অবস্থা
    print("\nটেস্ট ৫: খাতার অবস্থা")
    print("খাতা:", khata)
    print(f"মোট বাকি: ৳{total_due(khata)}")
    report(khata)

    # টেস্ট ৬: জামাল খাতায় নেই
    print("\nটেস্ট ৬: pay জামাল 100")
    result = pay(khata, "জামাল", 100)
    if result is None:
        print("এই নামে কোনো বাকি নেই")

    # টেস্ট ৭: মাইনাস টাকা
    print("\nটেস্ট ৭: add_due রহিম -50")
    result = add_due(khata, "রহিম", -50)
    print(result)

    # ⭐ বোনাস টেস্ট: নতুন খালি খাতায় এক কলে তিনজন
    print("\n⭐ বোনাস: add_many")
    new_khata = {}
    add_many(new_khata, ("রহিম", 500), ("করিম", 1200), ("সুমি", 450))
    print("খাতা:", new_khata)
    report(new_khata)
