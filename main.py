import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask
import threading

# ⚠️ توکن ربات فیزیک خود را اینجا بگذارید
TOKEN = '9020676498:AAFUt9lZI1yGfohTwvSCS3JS0kdShY6coNw'
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "Physics Bot is running!"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# 📚 خواندن محتوا از فایل‌های جدا
from chapter1_data import LESSON, NOTES, FORMULAS, QUESTIONS, QUIZ
from chapter1_hard import HARD_QUESTIONS, HARD_QUIZ

CHAPTERS = {
    1: {
        "lesson": LESSON,
        "notes": NOTES,
        "formulas": FORMULAS,
        "questions": QUESTIONS,
        "quiz": QUIZ,
        "hard_questions": HARD_QUESTIONS,
        "hard_quiz": HARD_QUIZ,
    }
}

# ذخیره وضعیت کوییز کاربران
quiz_state = {}
hard_quiz_state = {}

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
        InlineKeyboardButton("📝 سؤالات (۵۰)", callback_data=f"questions_{ch}"),
    )
    kb.add(
        InlineKeyboardButton("🎯 کوییز (۵۰)", callback_data=f"quiz_{ch}"),
        InlineKeyboardButton("🔥 سؤالات سخت (۳۰)", callback_data=f"hard_{ch}"),
    )
    kb.add(
        InlineKeyboardButton("🔑 دیدن جواب‌ها", callback_data=f"answers_{ch}"),
    )
    kb.add(
        InlineKeyboardButton("🔙 بازگشت به فصل‌ها", callback_data="back_main"),
    )
    return kb

def hard_menu(ch):
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("📝 سؤالات تشریحی سخت", callback_data=f"hardq_{ch}"),
        InlineKeyboardButton("🎯 کوییز سخت", callback_data=f"hardquiz_{ch}"),
    )
    kb.add(
        InlineKeyboardButton("🔙 بازگشت", callback_data=f"chapter_{ch}"),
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
        "   📖 درسنامه | 📌 نکات | 📐 فرمول‌ها\n"
        "   📝 سؤالات | 🎯 کوییز | 🔥 سؤالات سخت | 🔑 دیدن جواب‌ها\n\n"
        "💡 در کوییز، اگه جواب رو اشتباه بزنی، راهنمایی کامل می‌گیری!\n\n"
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
            "   📖 درسنامه | 📌 نکات | 📐 فرمول‌ها\n"
            "   📝 سؤالات | 🎯 کوییز | 🔥 سؤالات سخت | 🔑 دیدن جواب‌ها\n\n"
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

    # سؤالات تشریحی معمولی
    if data.startswith("questions_"):
        ch = int(data.split("_")[1])
        text = f"📝 *سؤالات تشریحی فصل {ch}:*\n\n"
        for i, (q, a, exp) in enumerate(CHAPTERS[ch]["questions"], 1):
            text += f"{i}. {q}\n"
        text += "\n🔑 برای دیدن جواب‌ها، دکمه «دیدن جواب‌ها» رو بزن."
        bot.send_message(call.message.chat.id, text, parse_mode='Markdown')
        bot.answer_callback_query(call.id)
        return

    # دیدن جواب‌های سؤالات معمولی
    if data.startswith("answers_"):
        ch = int(data.split("_")[1])
        text = f"🔑 *جواب‌های سؤالات تشریحی فصل {ch}:*\n\n"
        for i, (q, a, exp) in enumerate(CHAPTERS[ch]["questions"], 1):
            text += f"{i}. {a}\n💡 {exp}\n\n"
        bot.send_message(call.message.chat.id, text, parse_mode='Markdown')
        bot.answer_callback_query(call.id)
        return

    # منوی سؤالات سخت
    if data.startswith("hard_"):
        ch = int(data.split("_")[1])
        bot.edit_message_text(
            f"🔥 سؤالات سخت فصل {ch} — یکی از بخش‌ها رو انتخاب کن:",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=hard_menu(ch)
        )
        bot.answer_callback_query(call.id)
        return

    # سؤالات تشریحی سخت (فقط سؤال، بدون جواب)
    if data.startswith("hardq_"):
        ch = int(data.split("_")[1])
        text = f"🔥 *سؤالات تشریحی سخت فصل {ch}:*\n\n"
        for i, (q, a, exp) in enumerate(CHAPTERS[ch]["hard_questions"], 1):
            text += f"{i}. {q}\n"
        text += "\n🔑 برای دیدن جواب‌ها، از دکمه «دیدن جواب‌ها» استفاده کن."
        bot.send_message(call.message.chat.id, text, parse_mode='Markdown')
        bot.answer_callback_query(call.id)
        return

    # کوییز سخت
    if data.startswith("hardquiz_"):
        ch = int(data.split("_")[1])
        hard_quiz_state[call.message.chat.id] = {"chapter": ch, "index": 0, "score": 0}
        send_quiz_question(call.message.chat.id, call.message.message_id, hard=True)
        bot.answer_callback_query(call.id)
        return

    # شروع کوییز معمولی
    if data.startswith("quiz_"):
        ch = int(data.split("_")[1])
        quiz_state[call.message.chat.id] = {"chapter": ch, "index": 0, "score": 0}
        send_quiz_question(call.message.chat.id, call.message.message_id, hard=False)
        bot.answer_callback_query(call.id)
        return

    # جواب کوییز معمولی
    if data.startswith("answer_"):
        chosen = int(data.split("_")[1])
        chat_id = call.message.chat.id
        state = quiz_state.get(chat_id)
        if not state:
            return
        ch = state["chapter"]
        idx = state["index"]
        q, opts, correct, hint = CHAPTERS[ch]["quiz"][idx]

        if chosen == correct:
            state["score"] += 1
            feedback = f"✅ *درست!* جواب صحیح: {opts[correct]}"
        else:
            feedback = (
                f"❌ *اشتباه!*\n"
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
            send_quiz_question(chat_id, None, hard=False)
        else:
            score = state["score"]
            total = len(CHAPTERS[ch]["quiz"])
            bot.edit_message_text(
                f"{feedback}\n\n🎉 کوییز تموم شد!\nامتیاز تو: *{score}* از *{total}*",
                chat_id=chat_id,
                message_id=call.message.message_id,
                parse_mode='Markdown'
            )
            del quiz_state[chat_id]
        bot.answer_callback_query(call.id)
        return

    # جواب کوییز سخت
    if data.startswith("hanswer_"):
        chosen = int(data.split("_")[1])
        chat_id = call.message.chat.id
        state = hard_quiz_state.get(chat_id)
        if not state:
            return
        ch = state["chapter"]
        idx = state["index"]
        q, opts, correct, hint = CHAPTERS[ch]["hard_quiz"][idx]

        if chosen == correct:
            state["score"] += 1
            feedback = f"✅ *درست!* جواب صحیح: {opts[correct]}"
        else:
            feedback = (
                f"❌ *اشتباه!*\n"
                f"جواب صحیح: *{opts[correct]}*\n\n"
                f"💡 *راهنما:* {hint}"
            )

        state["index"] += 1

        if state["index"] < len(CHAPTERS[ch]["hard_quiz"]):
            bot.edit_message_text(
                f"{feedback}\n\n➡️ سؤال بعدی...",
                chat_id=chat_id,
                message_id=call.message.message_id,
                parse_mode='Markdown'
            )
            send_quiz_question(chat_id, None, hard=True)
        else:
            score = state["score"]
            total = len(CHAPTERS[ch]["hard_quiz"])
            bot.edit_message_text(
                f"{feedback}\n\n🎉 کوییز سخت تموم شد!\nامتیاز تو: *{score}* از *{total}*",
                chat_id=chat_id,
                message_id=call.message.message_id,
                parse_mode='Markdown'
            )
            del hard_quiz_state[chat_id]
        bot.answer_callback_query(call.id)
        return

def send_quiz_question(chat_id, edit_msg_id, hard=False):
    if hard:
        state = hard_quiz_state.get(chat_id)
        if not state:
            return
        ch = state["chapter"]
        idx = state["index"]
        q, opts, correct, hint = CHAPTERS[ch]["hard_quiz"][idx]
        prefix = "hanswer_"
        total = len(CHAPTERS[ch]["hard_quiz"])
    else:
        state = quiz_state.get(chat_id)
        if not state:
            return
        ch = state["chapter"]
        idx = state["index"]
        q, opts, correct, hint = CHAPTERS[ch]["quiz"][idx]
        prefix = "answer_"
        total = len(CHAPTERS[ch]["quiz"])

    kb = InlineKeyboardMarkup(row_width=2)
    for i, opt in enumerate(opts):
        kb.add(InlineKeyboardButton(opt, callback_data=f"{prefix}{i}"))

    text = f"🎯 سؤال {idx+1} از {total}\n\n{q}"

    if edit_msg_id:
        bot.edit_message_text(text, chat_id=chat_id, message_id=edit_msg_id, reply_markup=kb)
    else:
        bot.send_message(chat_id, text, reply_markup=kb)

if __name__ == "__main__":
    threading.Thread(target=run_flask).start()
    print("✅ ربات فیزیک دهم روشن شد!")
    bot.infinity_polling()
