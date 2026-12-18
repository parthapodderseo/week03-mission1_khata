# ==========================================================
# পাইথন মিশন ১ (সপ্তাহ ৪): রাইড অ্যাপের ভাড়া মিটার 🛵🚗
# Class 06 (OOP): class, inheritance, super(), encapsulation,
#                 @property, polymorphism
#
# ভাড়ার নিয়ম:
#   Bike : বেস ৳20 + প্রতি কি.মি. ৳12
#   CNG  : বেস ৳30 + প্রতি কি.মি. ৳18
#   Car  : বেস ৳60 + প্রতি কি.মি. ৳30, AC চালালে আরও ৳50
#   Truck: বেস ৳150 + প্রতি কি.মি. ৳40  (বোনাস)
# ==========================================================


# ---------- ১. Parent class: Ride ----------
class Ride:
    # class attribute: সব রাইডের জন্য একটাই কপি, class-এর গায়ে থাকে
    base = 0
    per_km = 0
    total_rides = 0          # এ পর্যন্ত কয়টা রাইড তৈরি হলো

    def __init__(self, rider, km):
        # instance attribute: প্রতিটা রাইডের নিজের আলাদা তথ্য
        self.rider = rider
        self.km = km
        # counter বাড়াচ্ছি class-এ (Ride.total_rides), self-এ না।
        # self.total_rides += 1 লিখলে শুধু এই রাইডের ভেতরে নতুন একটা
        # ভেরিয়েবল তৈরি হতো, আসল counter বাড়তো না।
        Ride.total_rides += 1

    def fare(self):
        # self.base আর self.per_km আগে child class-এ খোঁজে,
        # না পেলে Ride-এরটা নেয়। তাই একটা fare() দিয়েই সব গাড়ি চলে।
        return self.base + self.per_km * self.km

    # বোনাস ২: print(ride) দিলে সুন্দর করে দেখাবে
    def __str__(self):
        # type(self).__name__ দিয়ে class-এর নাম পাই: Bike, CNG, Car...
        name = type(self).__name__
        return f"{name} | {self.rider} | {self.km} কি.মি. | ৳{self.fare()}"


# ---------- ২. Child class: শুধু নিজের base আর per_km বদলায় ----------
class Bike(Ride):
    base = 20
    per_km = 12


class CNG(Ride):
    base = 30
    per_km = 18


# ---------- ৩. Car: বাড়তি AC অপশন ----------
class Car(Ride):
    base = 60
    per_km = 30
    ac_charge = 50

    def __init__(self, rider, km, ac=False):
        # rider আর km সেট করা + counter বাড়ানো, এই কাজ Ride-ই করবে
        super().__init__(rider, km)
        self.ac = ac              # শুধু Car-এর নিজের বাড়তি তথ্য

    def fare(self):
        # হিসাব নতুন করে লিখছি না: আগে Ride-এর হিসাবটা নিই
        total = super().fare()
        if self.ac:               # এটা AC চেক, গাড়ির ধরন চেক না
            total += self.ac_charge
        return total


# ---------- বোনাস ১: Truck ----------
# নতুন গাড়ি যোগ করতে শুধু এইটুকু লাগলো, লুপে কোনো পরিবর্তন নেই
class Truck(Ride):
    base = 150
    per_km = 40


# ---------- ৪. Driver: প্রাইভেট ব্যালেন্সসহ ওয়ালেট ----------
class Driver:
    def __init__(self, name):
        self.name = name
        # দুইটা আন্ডারস্কোর (__) মানে private: বাইরে থেকে সরাসরি ধরা যাবে না
        self.__balance = 0

    @property
    def balance(self):
        # শুধু পড়া যাবে। কোনো setter নেই, তাই বাইরে থেকে বদলানো যাবে না
        return self.__balance

    def complete(self, ride):
        fare = ride.fare()
        commission = fare * 20 / 100      # ২০% কোম্পানির
        earning = fare * 80 / 100         # ৮০% ড্রাইভারের
        self.__balance += earning
        print(f"✅ {ride.rider}-এর রাইড শেষ: ভাড়া ৳{fare}, "
              f"কমিশন ৳{commission}, ড্রাইভার পেল ৳{earning}")
        return commission

    def withdraw(self, amount):
        if amount <= 0:
            print("❌ টাকার পরিমাণ ০-এর বেশি হতে হবে")
        elif amount > self.__balance:
            print("❌ ব্যালেন্স যথেষ্ট নেই")
        else:
            self.__balance -= amount
            print(f"💵 ৳{amount} তোলা হলো। বাকি ব্যালেন্স ৳{self.__balance}")


# ---------- ৫. Polymorphism: একটা লুপে সবার ভাড়া ----------
def print_fares(rides):
    # এখানে কোনো "if Bike / if Car" নেই। প্রতিটা রাইড নিজেই জানে
    # তার fare() কীভাবে হিসাব হবে, আর print() তার __str__ ডাকে।
    for ride in rides:
        print(ride)


# ==========================================================
# 🧪 টেস্ট: মিলন ভাইয়ের আজকের ৪টা রাইড
# ==========================================================
milon = Driver("মিলন")

rides = [
    Bike("রাফি", 5),
    CNG("নীলা", 10),
    Car("তানভীর", 10, ac=True),
    Car("সুমি", 4),               # ac দিইনি, তাই ডিফল্ট False
]

print("===== আজকের রাইডগুলো =====")
print_fares(rides)

print("\n===== রাইড শেষ, ওয়ালেটে টাকা যোগ =====")
total_fare = 0
total_commission = 0
for ride in rides:
    total_fare += ride.fare()
    total_commission += milon.complete(ride)

print("\n===== আজকের হিসাব =====")
print(f"মোট ভাড়া ৳{total_fare} | কোম্পানির কমিশন ৳{total_commission} | "
      f"মিলন ভাইয়ের ব্যালেন্স ৳{milon.balance}")
print(f"Ride.total_rides = {Ride.total_rides}")

print("\n===== টাকা তোলা =====")
milon.withdraw(500)     # ব্যালেন্স ৳204 থাকবে
milon.withdraw(300)     # ব্যালেন্স যথেষ্ট নেই
milon.withdraw(-50)     # ০-এর বেশি হতে হবে

# নিচের লাইনটা চালালে AttributeError আসে, কারণ balance-এর শুধু
# @property (পড়ার রাস্তা) আছে, লেখার রাস্তা (setter) নেই।
# এটাই আমরা চাই: বাইরে থেকে কেউ ব্যালেন্স বদলাতে পারবে না।
# টেস্ট করা হয়ে গেছে, তাই লাইনটা কমেন্ট করে রাখলাম:
# milon.balance = 5000

print("\n===== বোনাস ১: Truck যোগ করলাম, লুপ একই আছে =====")
rides.append(Truck("জসিম", 20))
print_fares(rides)      # একদম একই ফাংশন, কোনো পরিবর্তন ছাড়াই চলছে 🎉
