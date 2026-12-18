# ==========================================================
# পাইথন মিশন ২ (সপ্তাহ ৪): কোচিংয়ের ফি খাতা, যেটা হারায় না 💾
# Class 07: File handling (pathlib, json, csv, log) + Exception
#           handling (try/except, raise)
#
# ডাটা থাকে data/fees.json ফাইলে, এই গঠনে:
#   {"রাফি": {"fee": 1500, "paid": 0}, ...}
# প্রতিটা জমার লগ:   data/payments.log
# CSV রিপোর্ট:        data/fee_report.csv
# নষ্ট ফাইলের ব্যাকআপ: data/fees_backup.json (বোনাস)
# ==========================================================

import csv
import json
from datetime import datetime
from pathlib import Path


# ---------- ১. ফাইলের ঠিকানা (pathlib) ----------
# __file__ মানে এই .py ফাইলটা। তার parent ফোল্ডারের ভেতরে data ফোল্ডার।
# এভাবে লিখলে যেকোনো জায়গা থেকে রান করলেও data একই জায়গায় থাকবে।
DATA_DIR = Path(__file__).parent / "data"
FEES_FILE = DATA_DIR / "fees.json"
BACKUP_FILE = DATA_DIR / "fees_backup.json"
LOG_FILE = DATA_DIR / "payments.log"
CSV_FILE = DATA_DIR / "fee_report.csv"

# data ফোল্ডার না থাকলে বানিয়ে নেবে। exist_ok=True দিলে
# ফোল্ডার আগে থেকে থাকলেও কোনো error হবে না।
DATA_DIR.mkdir(exist_ok=True)


# ---------- ২. load_data(): JSON থেকে খাতা পড়া ----------
def load_data():
    try:
        text = FEES_FILE.read_text(encoding="utf-8")
        return json.loads(text)
    except FileNotFoundError:
        # প্রথমবার রান করলে ফাইলই থাকে না। এটা ভুল না, খালি খাতা দিয়ে শুরু।
        return {}
    except json.JSONDecodeError:
        print("⚠️ ফাইল নষ্ট, নতুন খাতা শুরু হচ্ছে")
        # বোনাস: নষ্ট ফাইলটা মুছে না ফেলে fees_backup.json নামে রেখে দিই,
        # যাতে পরে হাতে খুলে ঠিক করা যায়।
        # replace() আগের পুরনো backup থাকলে সেটার জায়গায় বসে যায়।
        FEES_FILE.replace(BACKUP_FILE)
        print(f"   পুরনো ফাইলটা রাখা আছে: {BACKUP_FILE.name}")
        return {}


# ---------- ৩. save_data(): খাতা JSON-এ লেখা ----------
def save_data(data):
    # ensure_ascii=False দিলে বাংলা নাম "\u09b0..." না হয়ে বাংলাতেই থাকে
    # indent=2 দিলে ফাইল খুললে সুন্দর করে সাজানো দেখায়
    text = json.dumps(data, ensure_ascii=False, indent=2)
    FEES_FILE.write_text(text, encoding="utf-8")


# ---------- ৪. পেমেন্টের লগ (append mode) ----------
def write_log(name, amount):
    time = datetime.now().strftime("%Y-%m-%d %H:%M")
    # "a" মানে append: আগের লাইনগুলো মুছবে না, শেষে নতুন লাইন যোগ হবে
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{time} | {name} | {amount}\n")


# ---------- ৫. টাকার ইনপুট নেওয়া ----------
def ask_amount(prompt):
    text = input(prompt).strip()
    try:
        # int("১৫০০") বাংলা অঙ্কেও কাজ করে, কিন্তু int("পাঁচশো") পারে না
        return int(text)
    except ValueError:
        # int()-এর নিজের মেসেজ ইংরেজিতে, তাই নিজের বাংলা মেসেজ দিয়ে
        # আবার ValueError পাঠাচ্ছি। মেনুর try/except এটা ধরে দেখাবে।
        raise ValueError("শুধু সংখ্যা লিখুন")


# ---------- ৬. মেনু ১: ছাত্র যোগ ----------
def add_student(data):
    name = input("ছাত্রের নাম: ").strip()
    if name == "":
        raise ValueError("নাম খালি রাখা যাবে না")
    if name in data:
        raise ValueError(f"{name} আগে থেকেই খাতায় আছে")

    fee = ask_amount("মাসিক ফি: ")
    if fee <= 0:
        raise ValueError("ফি ০ বা মাইনাস হতে পারে না")

    data[name] = {"fee": fee, "paid": 0}
    save_data(data)                       # যোগ করার সাথে সাথে সেভ
    print(f"✅ {name} যোগ হলো (মাসিক ফি ৳{fee})")


# ---------- ৭. মেনু ২: ফি জমা ----------
def pay_fee(data):
    name = input("ছাত্রের নাম: ").strip()
    # খাতায় নাম না থাকলে data[name] নিজেই KeyError দেবে।
    # টাকা চাওয়ার আগেই নাম যাচাই হয়ে যায়।
    student = data[name]
    due = student["fee"] - student["paid"]

    amount = ask_amount(f"কত টাকা জমা? (বাকি ৳{due}): ")
    if amount <= 0:
        raise ValueError("টাকা ০ বা মাইনাস হতে পারে না")
    if amount > due:
        raise ValueError(f"বাকির চেয়ে বেশি! {name}-এর বাকি মাত্র ৳{due}")

    student["paid"] += amount
    save_data(data)                       # জমার সাথে সাথে সেভ
    write_log(name, amount)
    print(f"✅ {name}-এর ৳{amount} জমা হলো, বাকি ৳{due - amount}")


# ---------- ৮. মেনু ৩: রিপোর্ট ----------
def show_report(data):
    if not data:
        print("খাতা এখনো খালি")
        return

    total_paid = 0
    total_due = 0
    print("\n----- ফি রিপোর্ট -----")
    for name, info in data.items():
        due = info["fee"] - info["paid"]
        print(f"{name}: ফি ৳{info['fee']} | জমা ৳{info['paid']} | বাকি ৳{due}")
        total_paid += info["paid"]
        total_due += due
    print("----------------------")
    print(f"মোট জমা ৳{total_paid} | মোট বাকি ৳{total_due}\n")


# ---------- ৯. মেনু ৪: CSV রিপোর্ট ----------
def make_csv(data):
    # utf-8-sig ফাইলের শুরুতে একটা চিহ্ন (BOM) দেয়, যেটা দেখে Excel
    # বোঝে এটা UTF-8, তাই বাংলা ঠিকঠাক দেখায়।
    # newline="" না দিলে Windows-এ প্রতি সারির পরে একটা ফাঁকা সারি আসে।
    with open(CSV_FILE, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["নাম", "মাসিক ফি", "জমা", "বাকি"])
        for name, info in data.items():
            due = info["fee"] - info["paid"]
            writer.writerow([name, info["fee"], info["paid"], due])
    print(f"✅ CSV তৈরি হলো: {CSV_FILE}")


# ---------- ১০. মূল মেনু ----------
def main():
    data = load_data()
    print(f"📒 খাতায় এখন {len(data)} জন ছাত্র আছে")

    while True:
        print("\n১. ছাত্র যোগ  ২. ফি জমা  ৩. রিপোর্ট  ৪. CSV রিপোর্ট  ০. বের হওয়া")
        choice = input("বেছে নিন: ").strip()

        # প্রতিটা কাজ try-এর ভেতরে, যাতে ভুল হলেও মেনু আবার আসে।
        # খালি except: লিখিনি, শুধু যেগুলো আশা করি সেগুলোই ধরছি।
        try:
            if choice in ("1", "১"):
                add_student(data)
            elif choice in ("2", "২"):
                pay_fee(data)
            elif choice in ("3", "৩"):
                show_report(data)
            elif choice in ("4", "৪"):
                make_csv(data)
            elif choice in ("0", "০"):
                print("খাতা সেভ করা আছে। আল্লাহ হাফেজ! 👋")
                break
            else:
                print("ভুল অপশন, আবার চেষ্টা করুন")
        except ValueError as e:
            # ask_amount() বা আমাদের নিজের raise করা মেসেজ
            print(f"❌ {e}")
        except KeyError:
            print("❌ এই নামে কোনো ছাত্র নেই")


main()
