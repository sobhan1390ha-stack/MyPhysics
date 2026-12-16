import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask
import threading

# ⚠️ توکن ربات چهارم خود را اینجا بگذارید
TOKEN = '9020676498:AAFUt9lZI1yGfohTwvSCS3JS0kdShY6coNw'
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "Physics Bot is running!"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# 📚 محتوای کامل فصل ۱
CHAPTER_1 = {
    "lesson": (
        "🔬 *درسنامه کامل فصل ۱: فیزیک و اندازه‌گیری*\n\n"
        "📌 *۱-۱ فیزیک: دانش بنیادی*\n"
        "فیزیک علم مطالعه پدیده‌های طبیعت است. فیزیک یک دانش بنیادی است زیرا زیربنای تمام مهندسی‌ها و فناوری‌هاست. "
        "فیزیک علمی تجربی است؛ قوانین آن باید توسط آزمایش آزمون شوند.\n\n"
        "📌 *۱-۲ مدل‌سازی در فیزیک*\n"
        "برای بررسی پدیده‌های پیچیده، مدل می‌سازیم. در مدل‌سازی، عوامل کم‌تأثیرتر را می‌توان نادیده گرفت.\n\n"
        "📌 *۱-۳ اندازه‌گیری و کمیت‌های فیزیکی*\n"
        "کمیت: هر چیزی که قابل اندازه‌گیری باشد. اندازه‌گیری یعنی مقایسه کمیت با یکای مناسب. "
        "کمیت‌های نرده‌ای (اسکالر) فقط اندازه دارند (طول، جرم، زمان، تندی). "
        "کمیت‌های برداری اندازه + جهت دارند (جابه‌جایی، سرعت، نیرو).\n\n"
        "📌 *۱-۴ دستگاه بین‌المللی یکاها (SI)*\n"
        "۷ کمیت پایه: طول (m)، جرم (kg)، زمان (s)، دما (K)، مقدار ماده (mol)، جریان (A)، شدت روشنایی (cd). "
        "کمیت‌های فرعی از ترکیب پایه‌ها ساخته می‌شوند.\n\n"
        "📌 *۱-۵ اندازه‌گیری: خطا و دقت*\n"
        "دقت وسیله: کوچک‌ترین تقسیم‌بندی ابزار. عدم قطعیت: ± نصف کوچک‌ترین تقسیم‌بندی. "
        "خطای نسبی = خطای مطلق ÷ مقدار واقعی. خطای درصدی = خطای نسبی × ۱۰۰.\n\n"
        "📌 *۱-۶ تخمین مرتبه بزرگی*\n"
        "برای حل سریع مسائل، مرتبه بزرگی کمیت‌ها را تخمین می‌زنیم (توان‌های ۱۰).\n\n"
        "📌 *۱-۷ چگالی*\n"
        "چگالی = جرم ÷ حجم (ρ = m/V). یکای SI: kg/m³. چگالی آب = 1000 kg/m³ = 1 g/cm³."
    ),
    "notes": (
        "📌 *نکات کلیدی فصل ۱:*\n\n"
        "• فیزیک علمی تجربی است.\n"
        "• کمیت نرده‌ای جهت ندارد؛ برداری جهت دارد.\n"
        "• ۷ کمیت پایه SI را حفظ کنید.\n"
        "• دقت ابزار = کوچک‌ترین تقسیم‌بندی.\n"
        "• عدم قطعیت = ± نصف کوچک‌ترین تقسیم‌بندی.\n"
        "• خطای نسبی = Δx/x؛ خطای درصدی = (Δx/x)×100.\n"
        "• چگالی آب = 1000 kg/m³ = 1 g/cm³."
    ),
    "formulas": (
        "📐 *فرمول‌های فصل ۱:*\n\n"
        "1️⃣ چگالی: ρ = m / V\n"
        "2️⃣ حجم مکعب: V = a³\n"
        "3️⃣ حجم استوانه: V = πr²h\n"
        "4️⃣ حجم کره: V = (4/3)πr³\n"
        "5️⃣ خطای نسبی: Δx / x\n"
        "6️⃣ خطای درصدی: (Δx / x) × 100\n"
        "7️⃣ نماد علمی: a × 10^n (1 ≤ a < 10)"
    ),
    "questions": [
        ("فیزیک را تعریف کنید و بگویید چرا دانش بنیادی است.", "فیزیک علم مطالعه طبیعت است. چون زیربنای همه مهندسی‌ها و فناوری‌هاست."),
        ("مدل‌سازی در فیزیک چیست؟", "ساده‌سازی پدیده با نادیده گرفتن عوامل کم‌تأثیر."),
        ("تفاوت کمیت نرده‌ای و برداری را با مثال بنویسید.", "نرده‌ای فقط اندازه دارد (جرم)؛ برداری اندازه و جهت دارد (نیرو)."),
        ("هفت کمیت پایه و یکاهای SI آن‌ها را نام ببرید.", "طول (m)، جرم (kg)، زمان (s)، دما (K)، مقدار ماده (mol)، جریان (A)، شدت روشنایی (cd)."),
        ("دقت وسیله اندازه‌گیری چیست؟", "کوچک‌ترین تقسیم‌بندی قابل خواندن ابزار."),
        ("عدم قطعیت اندازه‌گیری با خط‌کش میلی‌متری چقدر است؟", "±0.5 mm"),
        ("خطای نسبی و خطای درصدی را تعریف کنید.", "خطای نسبی = Δx/x؛ خطای درصدی = (Δx/x)×100."),
        ("چگالی جسمی به جرم ۲۰۰ گرم و حجم ۵۰ cm³ چقدر است؟", "ρ = 200/50 = 4 g/cm³ = 4000 kg/m³"),
        ("نماد علمی عدد ۰٫۰۰۰۴۵ را بنویسید.", "4.5 × 10⁻⁴"),
        ("تبدیل ۵ کیلومتر به متر.", "5000 متر"),
    ],
    # کوییز: (سؤال، گزینه‌ها، ایندکس جواب صحیح، راهنمای توضیحی)
    "quiz": [
        ("کدام کمیت پایه است؟",
         ["سرعت", "نیرو", "زمان", "چگالی"], 2,
         "زمان یکی از ۷ کمیت پایه در SI است. سرعت، نیرو و چگالی از کمیت‌های فرعی هستند."),
        ("یکای چگالی در SI چیست؟",
         ["kg/m³", "g/cm³", "N/m²", "m/s"], 0,
         "چگالی = جرم ÷ حجم، پس یکای SI آن kg/m³ است. g/cm³ یکای رایج (غیر SI) است."),
        ("کدام یک کمیت برداری است؟",
         ["جرم", "طول", "نیرو", "زمان"], 2,
         "نیرو هم اندازه و هم جهت دارد، پس برداری است. جرم، طول و زمان فقط اندازه دارند (نرده‌ای)."),
        ("نماد علمی 0.00052 کدام است؟",
         ["5.2×10⁻⁴", "52×10⁻⁵", "0.52×10⁻³", "5.2×10⁴"], 0,
         "در نماد علمی باید عدد بین ۱ و ۱۰ باشد و 0.00052 = 5.2 × 10⁻⁴."),
        ("دقت خط‌کش میلی‌متری چقدر است؟",
         ["0.1 mm", "0.5 mm", "1 mm", "5 mm"], 2,
         "دقت هر وسیله برابر کوچک‌ترین تقسیم‌بندی آن است. خط‌کش میلی‌متری دقت 1 mm دارد."),
        ("عدم قطعیت خط‌کش میلی‌متری چقدر است؟",
         ["±0.1 mm", "±0.5 mm", "±1 mm", "±5 mm"], 1,
         "عدم قطعیت = نصف کوچک‌ترین تقسیم‌بندی. برای خط‌کش میلی‌متری: ±0.5 mm."),
        ("چگالی جسمی با جرم ۳۰۰g و حجم ۱۰۰cm³ چقدر است؟",
         ["3 g/cm³", "30 g/cm³", "0.3 g/cm³", "3000 g/cm³"], 0,
         "ρ = m/V = 300/100 = 3 g/cm³."),
        ("کدام یک کمیت نرده‌ای است؟",
         ["جابه‌جایی", "سرعت", "تندی", "نیرو"], 2,
         "تندی فقط اندازه دارد (نرده‌ای)، اما جابه‌جایی، سرعت و نیرو جهت هم دارند (برداری)."),
        ("1 کیلوگرم چند گرم است؟",
         ["10", "100", "1000", "10000"], 2,
         "پیشوند کیلو به معنی ۱۰۰۰ است، پس 1 kg = 1000 g."),
        ("کدام یک از ویژگی‌های یکای مناسب است؟",
         ["تغییرپذیر بودن", "قابل بازتولید نبودن", "تغییرناپذیری", "وابستگی به مکان"], 2,
         "یکای مناسب باید تغییرناپذیر، قابل بازتولید و مستقل از مکان باشد."),
    ]
}

CHAPTERS = {1: CHAPTER_1}
quiz_state = {}

def main_menu():
    kb = InlineKeyboardMarkup(row_width=3)
    kb.add(
        InlineKeyboardButton("📘 فصل ۱", callback_data="chapter_1"),
        InlineKeyboardButton("📗 فصل ۲", callback_data="chapter_2"),
        InlineKeyboardButton("📕 فصل ۳", callback_data="chapter_3"),
    )
    kb.add(
        InlineKeyboardButton("📙 فصل ۴", callback_data="chapter_4"),
        InlineKeyboardButton("📔 فصل ۵", callback_data="chapter_5"),
    )
    kb.add(
        InlineKeyboardButton("❓ راهنما", callback_data="help_msg"),
    )
    return kb

def chapter_menu(ch):
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("📖 درسنامه", callback_data=f"lesson_{ch}"),
        InlineKeyboardButton("📌 نکات", callback_data=f"notes_{ch}"),
    )
    kb.add(
        InlineKeyboardButton("📐 فرمول‌ها", callback_data=f"formulas_{ch}"),
        InlineKeyboardButton("📝 سؤالات", callback_data=f"questions_{ch}"),
    )
    kb.add(
        InlineKeyboardButton("🎯 کوییز", callback_data=f"quiz_{ch}"),
    )
    kb.add(
        InlineKeyboardButton("🔙 بازگشت به فصل‌ها", callback_data="back_main"),
    )
    return kb

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(
        message,
        "سلام! 👋\n"
        "به ربات درسنامه فیزیک دهم (رشته ریاضی) خوش اومدی.\n\n"
        "📚 *راهنما:*\n"
        "1️⃣ روی دکمه «فصل ۱» بزن.\n"
        "2️⃣ یکی از گزینه‌ها رو انتخاب کن:\n"
        "   📖 درسنامه | 📌 نکات | 📐 فرمول‌ها | 📝 سؤالات | 🎯 کوییز\n\n"
        "💡 در کوییز، اگه جواب رو اشتباه بزنی، راهنمایی می‌گیری تا یاد بگیری!\n\n"
        "🚧 فصل‌های ۲ تا ۵ به زودی اضافه می‌شن.",
        reply_markup=main_menu(),
        parse_mode='Markdown'
    )

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    data = call.data

    if data == "back_main":
        bot.edit_message_text(
            "یک فصل رو انتخاب کن:",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=main_menu()
        )
        return

    if data == "help_msg":
        bot.edit_message_text(
            "📚 *راهنمای استفاده:*\n\n"
            "1️⃣ روی یکی از دکمه‌های فصل بزن.\n"
            "2️⃣ یکی از بخش‌ها رو انتخاب کن:\n"
            "   📖 درسنامه | 📌 نکات | 📐 فرمول‌ها | 📝 سؤالات | 🎯 کوییز\n\n"
            "💡 در کوییز، اگه جواب رو اشتباه بزنی، راهنمایی کامل می‌گیری!\n\n"
            "🔙 برای بازگشت به منوی اصلی، دکمه «بازگشت به فصل‌ها» رو بزن.",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=main_menu(),
            parse_mode='Markdown'
        )
        bot.answer_callback_query(call.id)
        return

    if data.startswith("chapter_"):
        ch = int(data.split("_")[1])
        if ch not in CHAPTERS:
            bot.answer_callback_query(call.id, f"🚧 فصل {ch} به زودی اضافه می‌شه!")
            return
        bot.edit_message_text(
            f"📚 فصل {ch} — یکی از بخش‌ها رو انتخاب کن:",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=chapter_menu(ch)
        )
        return

    if data.startswith("lesson_"):
        ch = int(data.split("_")[1])
        bot.send_message(call.message.chat.id, CHAPTERS[ch]["lesson"], parse_mode='Markdown')
        bot.answer_callback_query(call.id)
        return

    if data.startswith("notes_"):
        ch = int(data.split("_")[1])
        bot.send_message(call.message.chat.id, CHAPTERS[ch]["notes"], parse_mode='Markdown')
        bot.answer_callback_query(call.id)
        return

    if data.startswith("formulas_"):
        ch = int(data.split("_")[1])
        bot.send_message(call.message.chat.id, CHAPTERS[ch]["formulas"], parse_mode='Markdown')
        bot.answer_callback_query(call.id)
        return

    if data.startswith("questions_"):
        ch = int(data.split("_")[1])
        text = f"📝 *سؤالات تشریحی فصل {ch}:*\n\n"
        for i, (q, a) in enumerate(CHAPTERS[ch]["questions"], 1):
            text += f"{i}. {q}\n✅ پاسخ: {a}\n\n"
        bot.send_message(call.message.chat.id, text, parse_mode='Markdown')
        bot.answer_callback_query(call.id)
        return

    if data.startswith("quiz_"):
        ch = int(data.split("_")[1])
        quiz_state[call.message.chat.id] = {"chapter": ch, "index": 0, "score": 0}
        send_quiz_question(call.message.chat.id, call.message.message_id)
        bot.answer_callback_query(call.id)
        return

    if data.startswith("answer_"):
        chosen = int(data.split("_")[1])
        chat_id = call.message.chat.id
        state = quiz_state.get(chat_id)
        if not state:
            return

        ch = state["chapter"]
        idx = state["index"]
        # unpack کردن تاپل ۴ عضوی (سؤال، گزینه‌ها، ایندکس درست، راهنما)
        q, opts, correct, hint = CHAPTERS[ch]["quiz"][idx]

        if chosen == correct:
            state["score"] += 1
            feedback = f"✅ آفرین! جواب صحیح: *{opts[correct]}*"
        else:
            feedback = (
                f"❌ اشتباه بود!\n"
                f"جواب صحیح: *{opts[correct]}*\n\n"
                f"💡 *راهنما:* {hint}"
            )

        state["index"] += 1

        if state["index"] < len(CHAPTERS[ch]["quiz"]):
            bot.edit_message_text(
                f"{feedback}\n\n➡️ سؤال بعدی...",
                chat_id=chat_id,
                message_id=call.message.message_id,
                parse_mode='Markdown'
            )
            send_quiz_question(chat_id, None)
        else:
            score = state["score"]
            total = len(CHAPTERS[ch]["quiz"])
            bot.edit_message_text(
                f"{feedback}\n\n🎉 کوییز تموم شد!\n"
                f"امتیاز تو: *{score}* از *{total}*",
                chat_id=chat_id,
                message_id=call.message.message_id,
                parse_mode='Markdown'
            )
            del quiz_state[chat_id]
        bot.answer_callback_query(call.id)
        return

def send_quiz_question(chat_id, edit_msg_id):
    state = quiz_state.get(chat_id)
    if not state:
        return

    ch = state["chapter"]
    idx = state["index"]
    q, opts, correct, hint = CHAPTERS[ch]["quiz"][idx]

    kb = InlineKeyboardMarkup(row_width=2)
    for i, opt in enumerate(opts):
        kb.add(InlineKeyboardButton(opt, callback_data=f"answer_{i}"))

    text = f"🎯 سؤال {idx+1} از {len(CHAPTERS[ch]['quiz'])}\n\n{q}"

    if edit_msg_id:
        bot.edit_message_text(text, chat_id=chat_id, message_id=edit_msg_id, reply_markup=kb)
    else:
        bot.send_message(chat_id, text, reply_markup=kb)

if __name__ == "__main__":
    threading.Thread(target=run_flask).start()
    print("✅ ربات فیزیک دهم روشن شد!")
    bot.infinity_polling()
