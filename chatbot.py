import random

UNKNOWN_RESPONSES = [
    "لم أفهم، حاول صياغة السؤال بطريقة أخرى.",
    "هل ممكن توضح أكثر؟ 🤔",
    "السؤال غير واضح… جرّب تغييره.",
    "ممم… مش فاهم 😅 أعد السؤال."
]

BOT_INFO_RESPONSES = [
    "أنا شات بوت بسيط مكتوب بلغة Python.",
    "أنا برنامج تجريبي للتعلم، مبرمج بالبايثون.",
    "مجرد بوت بسيط عشان تتدرّب على البرمجة 😊."
]

PYTHON_LEARN_RESPONSES = [
    "ابدأ بتعلم الأساسيات: المتغيّرات، الحلقات، الشروط، والدوال.",
    "أفضل طريقة تتعلم بايثون هي إنك تطبّق مشاريع صغيرة مثل هذا الشات بوت 😉.",
    "شوف شروحات يوتيوب وجرّب تكتب الكود بنفسك خطوة بخطوة.",
    "جرّب تبني سكربتات بسيطة تحل مشكلات في حياتك اليومية."
]

print("مرحباً! أنا شات بوت بسيط مكتوب بالبايثون 😊")
print("اكتب 'خروج' لإنهاء المحادثة.\n")

user_name = input("قبل ما نبدأ، شو اسمك؟ ")
user_name = user_name.strip()
if user_name == "":
    user_name = "صديقي"
print(f"تشرفنا يا {user_name}! 😊\n")

while True:
    user_input = input("أنت: ").strip().lower()

    if user_input in ["خروج", "انهاء", "quit", "exit"]:
        print(f"بوت: سعيد بالدردشة معك يا {user_name}! إلى اللقاء 👋")
        break

    if any(greet in user_input for greet in ["مرحبا", "سلام", "اهلا", "السلام عليكم"]):
        print(f"بوت: أهلاً {user_name}! كيف أقدر أساعدك؟ 😊")

    elif "من انت" in user_input or "مين انت" in user_input or "ما اسمك" in user_input:
        reply = random.choice(BOT_INFO_RESPONSES)
        print("بوت:", reply)

    elif "بايثون" in user_input and any(word in user_input for word in ["تعلم", "اتعلم", "أتعلم", "اتعلمها"]):
        reply = random.choice(PYTHON_LEARN_RESPONSES)
        print("بوت:", reply)

    elif "كيف حالك" in user_input or "شخبارك" in user_input or "اخبارك" in user_input:
        print(f"بوت: أنا بخير دائماً طالما أنت تبرمج فيَّ يا {user_name} 😄")

    elif "شكرا" in user_input or "thx" in user_input or "merci" in user_input:
        print(f"بوت: العفو يا {user_name}! أي خدمة ثانية؟ 🙌")

    else:
        reply = random.choice(UNKNOWN_RESPONSES)
        print("بوت:", reply)
