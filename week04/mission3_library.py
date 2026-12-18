# ==========================================================
# পাইথন মিশন ৩ (সপ্তাহ ৪, শুক্রবার): পাড়ার পাঠাগার 📚
# OOP (class, inheritance, super) + File (json, csv, log)
#     + Error Handling (নিজের Exception class)
#
# ডাটা থাকে data/ ফোল্ডারে:
#   data/library.json  → সব বই আর সদস্যের তথ্য
#   data/library.log   → প্রতিটা ধার/ফেরত (INFO) আর ভুল (WARNING)
#   data/fines.csv     → বোনাস: কে মোট কত জরিমানা দিয়েছে
# ==========================================================

import csv
import json
import logging
from pathlib import Path


# ---------- ১. ফাইলের ঠিকানা ----------
DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "library.json"
LOG_FILE = DATA_DIR / "library.log"
CSV_FILE = DATA_DIR / "fines.csv"
DATA_DIR.mkdir(exist_ok=True)

# logging একবার সেট করলেই হয়। এরপর logging.info() / logging.warning()
# লিখলে লাইনটা সময় আর লেভেলসহ library.log-এ যোগ হবে (append)।
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M",
    encoding="utf-8",
)

FREE_DAYS = 14        # ১৪ দিন পর্যন্ত জরিমানা নেই
FINE_PER_DAY = 5      # এরপর প্রতিদিন ৳5


# ---------- ২. নিজের Exception ----------
# সবগুলোর বাবা LibraryError। বাকি তিনটা তার থেকে inherit করে,
# তাই "except LibraryError" লিখলে তিনটাই ধরা পড়ে।
class LibraryError(Exception):
    pass


class BookNotAvailable(LibraryError):
    pass


class LimitExceeded(LibraryError):
    pass


class NotBorrowed(LibraryError):
    pass


# ---------- ৩. Class Book ----------
class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies

    def to_dict(self):
        # json-এ সেভ করার জন্য object-কে সাধারণ dict বানাই
        return {"title": self.title, "author": self.author, "copies": self.copies}


# ---------- ৪. Class Member আর StudentMember ----------
class Member:
    kind = "member"       # json-এ সদস্যের ধরন হিসেবে এটা সেভ হবে
    kind_bn = "সাধারণ"
    limit = 3             # একসাথে সর্বোচ্চ ৩টা বই

    def __init__(self, name, borrowed=None, total_fine=0):
        self.name = name
        # borrowed=[] সরাসরি default দিলে সব সদস্য একই list শেয়ার করে ফেলে,
        # তাই None দিয়ে এখানে নতুন list বানাচ্ছি।
        self.borrowed = borrowed if borrowed is not None else []
        self.total_fine = total_fine      # বোনাস: মোট কত জরিমানা দিয়েছে

    def fine(self, days):
        late_days = max(0, days - FREE_DAYS)   # ১৪ দিনের বেশি হলে তবেই দেরি
        return late_days * FINE_PER_DAY

    def to_dict(self):
        return {
            "type": self.kind,
            "name": self.name,
            "borrowed": self.borrowed,
            "total_fine": self.total_fine,
        }


class StudentMember(Member):
    kind = "student"
    kind_bn = "ছাত্র"
    limit = 2             # ছাত্ররা ২টা

    def fine(self, days):
        # বাবার (Member) নিয়মে হিসাব করে তার অর্ধেক।
        # // দিয়ে ভাগ করলে পূর্ণ সংখ্যা থাকে (আধা টাকার হিসাব রাখছি না)।
        return super().fine(days) // 2


# ---------- ৫. Class Library ----------
class Library:
    def __init__(self):
        self.books = {}       # {"হিমু": Book(...), ...}
        self.members = {}     # {"নীলা": StudentMember(...), ...}

    def add_book(self, book):
        self.books[book.title] = book

    def add_member(self, member):
        self.members[member.name] = member

    def find_member(self, name):
        if name not in self.members:
            raise ValueError(f"'{name}' নামে কোনো সদস্য নেই")
        return self.members[name]

    def borrow(self, member, title):
        book = self.books.get(title)          # না থাকলে None দেয়
        if book is None or book.copies == 0:
            raise BookNotAvailable(f"{title} এখন পাঠাগারে নেই")
        if len(member.borrowed) >= member.limit:
            raise LimitExceeded(
                f"{member.name} একসাথে {bn(member.limit)}টার বেশি বই নিতে পারবে না"
            )
        book.copies -= 1
        member.borrowed.append(title)
        logging.info(f"ধার | {member.name} নিল '{title}' (বাকি কপি {book.copies})")

    def return_book(self, member, title, days):
        if title not in member.borrowed:
            raise NotBorrowed(f"{member.name} '{title}' বইটা নেয়নি")
        member.borrowed.remove(title)
        self.books[title].copies += 1
        fine = member.fine(days)              # Member না Student, নিজেই বুঝে নেয়
        member.total_fine += fine
        logging.info(f"ফেরত | {member.name} দিল '{title}', {days} দিন পর, জরিমানা ৳{fine}")
        return fine

    def total_collected(self):
        return sum(m.total_fine for m in self.members.values())

    # ----- save / load -----
    def save(self):
        data = {
            "books": [b.to_dict() for b in self.books.values()],
            "members": [m.to_dict() for m in self.members.values()],
        }
        text = json.dumps(data, ensure_ascii=False, indent=2)
        DATA_FILE.write_text(text, encoding="utf-8")
        self.export_fines()                   # বোনাস: CSV-ও সাথে সাথে আপডেট

    def load(self):
        if not DATA_FILE.exists():
            self.start_data()
            return
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        for b in data["books"]:
            self.add_book(Book(b["title"], b["author"], b["copies"]))
        for m in data["members"]:
            # "type" দেখে ঠিক class বেছে নিই, যাতে নীলা আবার StudentMember হয়
            if m["type"] == "student":
                cls = StudentMember
            else:
                cls = Member
            self.add_member(cls(m["name"], m["borrowed"], m["total_fine"]))

    def start_data(self):
        # library.json না থাকলে এই শুরুর ডাটা দিয়ে শুরু
        self.add_book(Book("পথের পাঁচালী", "বিভূতিভূষণ বন্দ্যোপাধ্যায়", 2))
        self.add_book(Book("হিমু", "হুমায়ূন আহমেদ", 1))
        self.add_book(Book("ফেলুদা সমগ্র", "সত্যজিৎ রায়", 1))
        self.add_member(Member("করিম"))
        self.add_member(StudentMember("নীলা"))
        print("📗 নতুন পাঠাগার: শুরুর ডাটা দিয়ে শুরু হলো")

    # ----- বোনাস: fines.csv -----
    def export_fines(self):
        # utf-8-sig দিলে Excel-এ বাংলা ঠিক দেখায়
        with open(CSV_FILE, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["নাম", "ধরন", "মোট জরিমানা"])
            for m in self.members.values():
                writer.writerow([m.name, m.kind, m.total_fine])


# ---------- ৬. ছোট সাহায্যকারী ফাংশন ----------
def bn(number):
    # 2 → "২"। শুধু মেসেজ সুন্দর দেখানোর জন্য।
    return str(number).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))


def ask_days():
    text = input("কত দিন পর ফেরত? ").strip()
    try:
        return int(text)          # "২০" বা "20" চলবে, "বিশ" চলবে না
    except ValueError:
        raise ValueError("দিনের ঘরে শুধু সংখ্যা লিখুন (যেমন 20)")


# ---------- ৭. মেনুর কাজগুলো ----------
def menu_borrow(library):
    member = library.find_member(input("সদস্যের নাম: ").strip())
    title = input("বইয়ের নাম: ").strip()
    library.borrow(member, title)
    print(f"✅ {member.name} নিল '{title}'")


def menu_return(library):
    member = library.find_member(input("সদস্যের নাম: ").strip())
    title = input("বইয়ের নাম: ").strip()
    days = ask_days()
    fine = library.return_book(member, title, days)
    print(f"✅ {member.name} ফেরত দিল '{title}'। জরিমানা ৳{fine}")


def show_books(library):
    print("\n----- বইয়ের অবস্থা -----")
    for b in library.books.values():
        print(f"{b.title} ({b.author}): {b.copies} কপি আছে")


def show_members(library):
    print("\n----- সদস্যদের অবস্থা -----")
    for m in library.members.values():
        books = ", ".join(m.borrowed) if m.borrowed else "কোনো বই নেই"
        print(f"{m.name} ({m.kind_bn}, লিমিট {m.limit}): {books} | মোট জরিমানা ৳{m.total_fine}")
    print(f"মোট জরিমানা আদায়: ৳{library.total_collected()}")


# ---------- ৮. মূল মেনু ----------
def main():
    library = Library()
    library.load()

    while True:
        print("\n১. বই ধার  ২. বই ফেরত  ৩. বইয়ের অবস্থা  ৪. সদস্যদের অবস্থা  ০. বের হওয়া")
        choice = input("বেছে নিন: ").strip()

        if choice in ("0", "০"):
            print("পাঠাগার বন্ধ, সব সেভ করা আছে 👋")
            break

        try:
            if choice in ("1", "১"):
                menu_borrow(library)
            elif choice in ("2", "২"):
                menu_return(library)
            elif choice in ("3", "৩"):
                show_books(library)
            elif choice in ("4", "৪"):
                show_members(library)
            else:
                print("ভুল অপশন, আবার চেষ্টা করুন")
        # এই একটা except দিয়েই BookNotAvailable, LimitExceeded, NotBorrowed
        # তিনটাই ধরা পড়ে, কারণ তিনটাই LibraryError-এর সন্তান।
        except LibraryError as e:
            name = type(e).__name__           # কোন ধরনের error, তার নাম
            print(f"❌ {name}: {e}")
            logging.warning(f"{name}: {e}")
        except ValueError as e:
            print(f"⚠️ {e}")

        library.save()                        # প্রতিটা কাজের পর সেভ


main()
