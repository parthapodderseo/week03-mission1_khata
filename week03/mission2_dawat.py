# ==========================================================
# পাইথন মিশন ২ (সপ্তাহ ৩): বিয়ের দাওয়াতের লিস্ট 💌
# Class 04 (Functions & Modules) + Class 05 (Data Structures)
#
# সমস্যা: বরপক্ষ আর কনেপক্ষ আলাদা লিস্ট দিয়েছে।
#   - এক লিস্টেই কিছু নাম দুবার লেখা
#   - কিছু মানুষ দুই পক্ষেরই আত্মীয়
# set ব্যবহার করে বের করব আসলে কয়টা কার্ড লাগবে,
# যাতে কেউ দুটো কার্ড না পায়।
# ==========================================================

# ---------- ০. তথ্য ----------
# দুই পক্ষের লিস্ট (list, কারণ এখানে duplicate নাম থাকতে পারে)
bor_pokkho = ["রহিম চাচা", "করিম মামা", "সুমি খালা", "জামাল ভাই", "রহিম চাচা", "নাসির স্যার"]
kone_pokkho = ["সুমি খালা", "নাসির স্যার", "রুবি আপা", "তানভীর", "রুবি আপা"]

# হলের তথ্য tuple-এ রাখলাম, কারণ এটা বদলাবে না
hall = ("শাপলা কমিউনিটি সেন্টার", 25)

# প্রতি প্লেট খাবারের দাম (টাকা)
PLATE_PRICE = 350

# 💡 hall[1] = 30 লিখলে কী হয়?
# উত্তর: এরর আসে ->
#   TypeError: 'tuple' object does not support item assignment
# কারণ: tuple হলো immutable, মানে একবার বানানোর পর এর ভেতরের
# কোনো মান বদলানো যায় না। list হলে বদলানো যেত, tuple-এ যায় না।
# এজন্যই হলের তথ্য tuple-এ রেখেছি: ভুল করে কেউ সিট সংখ্যা
# বদলে ফেলতে পারবে না। সত্যি বদলাতে চাইলে নতুন tuple বানাতে হবে:
#   hall = ("শাপলা কমিউনিটি সেন্টার", 30)


# ---------- ১. duplicate নাম খোঁজা ----------
def find_duplicates(lst):
    seen = set()        # যেসব নাম একবার দেখেছি
    duplicates = set()  # যেসব নাম দ্বিতীয়বার পেয়েছি

    for name in lst:
        # নামটা আগেই দেখে থাকলে, এটা duplicate
        if name in seen:
            duplicates.add(name)
        else:
            seen.add(name)

    return duplicates


# ---------- ২. লিস্ট পরিষ্কার করা ----------
def clean(lst):
    # set() দিলে duplicate নিজে থেকেই বাদ পড়ে যায়,
    # তারপর sorted() দিয়ে সাজানো list বানাই
    return sorted(set(lst))


# ---------- ৩. মোট অতিথি ----------
# per_card=4 হলো default parameter: না দিলে ধরে নেবে প্রতি কার্ডে ৪ জন
def total_guests(cards, per_card=4):
    return cards * per_card


# ---------- ⭐ বোনাস: যত খুশি লিস্টের union ----------
# *lists মানে যত খুশি লিস্ট পাঠানো যাবে, সব একটা tuple-এ আসবে
def all_guests(*lists):
    result = set()
    for lst in lists:
        result = result | set(lst)   # | মানে union (দুটো মিলিয়ে, কেউ দুবার নয়)
    return result


# ---------- ৪. হলের হিসাব ----------
def hall_report(guests):
    # tuple unpacking: hall-এর দুটো মান দুটো variable-এ চলে গেল
    name, capacity = hall

    if guests > capacity:
        return f"{name}ে {guests - capacity} জন বেশি হয়ে যাচ্ছে ⚠️"
    else:
        return f"{name}ে {capacity - guests}টা সিট খালি থাকবে ✅"


# ---------- ৫. পুরো রিপোর্ট ----------
def report(per_card=4):
    bor = set(bor_pokkho)
    kone = set(kone_pokkho)

    # set operation
    all_cards = bor | kone   # union: দুই পক্ষ মিলিয়ে সবাই
    both = bor & kone        # intersection: দুই পক্ষেই আছে
    only_bor = bor - kone    # difference: শুধু বরপক্ষে
    only_kone = kone - bor   # difference: শুধু কনেপক্ষে

    cards = len(all_cards)
    guests = total_guests(cards, per_card)
    cost = guests * PLATE_PRICE

    print("=" * 45)
    print(f"💌 দাওয়াতের হিসাব (প্রতি কার্ডে {per_card} জন)")
    print("=" * 45)
    print("বরপক্ষের duplicate :", find_duplicates(bor_pokkho))
    print("কনেপক্ষের duplicate:", find_duplicates(kone_pokkho))
    print("বরপক্ষ (পরিষ্কার)  :", clean(bor_pokkho))
    print("কনেপক্ষ (পরিষ্কার) :", clean(kone_pokkho))
    print(f"মোট কার্ড লাগবে    : {cards}টা")
    print("দুই পক্ষেরই আত্মীয়  :", ", ".join(sorted(both)))
    print("শুধু বরপক্ষের       :", ", ".join(sorted(only_bor)))
    print("শুধু কনেপক্ষের      :", ", ".join(sorted(only_kone)))
    print(f"মোট অতিথি          : {guests} জন")
    print(hall_report(guests))
    print(f"খাবারের মোট খরচ     : ৳{cost:,}")
    print()


# ---------- ৬. চালানো ----------
report(per_card=4)
report(per_card=3)

# বোনাস: বন্ধুদের লিস্ট
bondhu = ["তানভীর", "সাকিব", "জামাল ভাই"]
sobai = all_guests(bor_pokkho, kone_pokkho, bondhu)
print(f"⭐ বোনাস: তিন লিস্ট মিলিয়ে কার্ড লাগবে {len(sobai)}টা")
print(", ".join(sorted(sobai)))
