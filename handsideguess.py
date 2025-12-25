import random

# -------------------------------
# انتخاب تصادفی کامپیوتر 1
# -------------------------------
def get_computer1_choice():
    choices = ["palm","back"]  # palm=پشت, back=رو
    return random.choice(choices)

# -------------------------------
# انتخاب تصادفی کامپیوتر 2
# -------------------------------
def get_computer2_choice():
    choices = ["palm","back"]  # palm=پشت, back=رو
    return random.choice(choices)
    
# -------------------------------
# مقایسه انتخاب‌های کاربر و دو کامپیوتر
# -------------------------------
def moghaiese(user, computer1, computer2):
    # همه برابر هستند -> مساوی
    if user == computer1 == computer2:
        return "mosavi"
    # کاربر برنده است
    elif (user == 'palm' and computer1 == 'back' and computer2 == 'back') or \
         (user == 'back' and computer1 == 'palm' and computer2 == 'palm'):
        return "user barande shod"
    # کامپیوتر 1 برنده است
    elif (user == 'palm' and computer1 == 'back' and computer2 == 'palm') or \
         (user == 'back' and computer1 == 'palm' and computer2 == 'back'):
        return "computer1 barande shod"
    # در غیر این صورت کامپیوتر 2 برنده است
    else:
        return "computer2 barande shod"

# -------------------------------
# تابع اصلی بازی
# -------------------------------
def play_game():
    # امتیاز اولیه بازیکن‌ها
    computer1_score = 0
    computer2_score = 0
    user_score = 0

    # خوش‌آمدگویی
    print("----------------------------------")
    print("Bazi harki tak biare khoshamadid")
    print("----------------------------------")
    print("(palm)=پشت / (back)=رو")
    print("برای خروج تایپ کنید: exit")

    # -------------------------------
    # حلقه اصلی بازی
    # -------------------------------
    while True:
        # گرفتن ورودی از کاربر و تبدیل به حروف کوچک
        user_select = input("palm/back entekhab konid: ").lower()
        
        # اگر کاربر exit تایپ کرد، بازی تمام می‌شود
        if user_select == "exit":
            break
        
        # بررسی ورودی نامعتبر
        if user_select not in ["palm", "back"]:
            print("Vorodi na motabar ast")
            continue

        # انتخاب کامپیوترها
        computer1_select = get_computer1_choice()
        print("Entekhab computer1:", computer1_select)

        computer2_select = get_computer2_choice()
        print("Entekhab computer2:", computer2_select)

        # محاسبه نتیجه
        result = moghaiese(user_select, computer1_select, computer2_select)
        print("Natije:", result)

        # -------------------------------
        # بروزرسانی امتیازها
        # -------------------------------
        if result == "user barande shod":
            user_score += 1
        elif result == "computer1 barande shod":
            computer1_score += 1
        elif result == "computer2 barande shod":
            computer2_score += 1
        # مساوی
        else:
            pass

        # نمایش امتیازها بعد از هر دست
        print(f"Emtiaz shoma: {user_score} , Emtiaz computer1: {computer1_score}, Emtiaz computer2: {computer2_score}")
        print("-------------------------------------------------------------")

# -------------------------------
# اجرای بازی
# -------------------------------
play_game()
