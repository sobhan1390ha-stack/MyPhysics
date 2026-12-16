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
from chapter1_lesson import LESSON, NOTES, FORMULAS
from chapter1_q1 import QUESTIONS_1
from chapter1_q2 import QUESTIONS_2
from chapter1_quiz1 import QUIZ_1
from chapter1_quiz2 import QUIZ_2
from chapter1_hardq1 import HARD_Q_1
from chapter1_hardq2 import HARD_Q_2
from chapter1_hardquiz1 import HARD_QUIZ_1
from chapter1_hardquiz2 import HARD_QUIZ_2

QUESTIONS = QUESTIONS_1 + QUESTIONS_2
QUIZ = QUIZ_1 + QUIZ_2
HARD_Q = HARD_Q_1 + HARD_Q_2
HARD_QUIZ = HARD_QUIZ_1 + HARD_QUIZ_2

CHAPTERS = {
    1: {
        "lesson": LESSON,
        "notes": NOTES,
        "formulas": FORMULAS,
        "questions": QUESTIONS,
        "quiz": QUIZ,
        "hard_questions": HARD_Q,
        "hard_quiz": HARD_QUIZ,
    }
}

quiz_state = {}
hard_quiz_state = {}
q_state = {}
hard_q_state = {}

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
    kb.add(InlineKeyboardButton("❓ راهنما", callback_data="help_msg"))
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
        InlineKeyboardButton("🔥 سؤالات سخت", callback_data=f"hard_{ch}"),
    )
    kb.add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    return kb

def hard_menu(ch):
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("📝 سؤالات تشریحی سخت", callback_data=f"hardq_{ch}"),
        InlineKeyboardButton("🎯 کوییز سخت", callback_data=f"hardquiz_{ch}"),
    )
    kb.add(InlineKeyboardButton("🔙 بازگشت", callback_data=f"chapter_{ch}"))
    return kb

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(
        message,
        "سلام! 👋\nبه ربات درسنامه فیزیک دهم خوش اومدی.\n\n"
        "📚 راهنما:\n"
        "1️⃣ روی دکمه «فصل ۱» بزن.\n"
        "2️⃣ یکی از گزینه‌ها رو انتخاب کن.\n\n"
        "💡 در سؤالات، اول خودت فکر کن. اگه نتونستی، «🔑 دیدن جواب» رو بزن.\n\n"
        "🎯 در کوییز، اگه اشتباه بزنی، راهنمایی کامل می‌گیری!",
        reply_markup=main_menu()
    )

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    data = call.data
    chat_id = call.message.chat.id
    msg_id = call.message.message_id

    if data == "back_main":
        bot.edit_message_text("یک فصل رو انتخاب کن:", chat_id=chat_id, message_id=msg_id, reply_markup=main_menu())
        return

    if data == "help_msg":
        bot.edit_message_text(
            "📚 راهنما:\n\n"
            "1️⃣ روی یکی از فصل‌ها بزن.\n"
            "2️⃣ یکی از بخش‌ها رو انتخاب کن.\n\n"
            "🔑 در سؤالات تشریحی، اول خودت جواب بده، بعد «دیدن جواب» رو بزن.",
            chat_id=chat_id, message_id=msg_id, reply_markup=main_menu()
        )
        bot.answer_callback_query(call.id)
        return

    if data.startswith("chapter_"):
        ch = int(data.split("_")[1])
        if ch not in CHAPTERS:
            bot.answer_callback_query(call.id, f"🚧 فصل {ch} به زودی!")
            return
        bot.edit_message_text(f"📚 فصل {ch} — یکی از بخش‌ها رو انتخاب کن:", chat_id=chat_id, message_id=msg_id, reply_markup=chapter_menu(ch))
        return

    if data.startswith("lesson_"):
        ch = int(data.split("_")[1])
        bot.send_message(chat_id, CHAPTERS[ch]["lesson"])
        bot.answer_callback_query(call.id)
        return

    if data.startswith("notes_"):
        ch = int(data.split("_")[1])
        bot.send_message(chat_id, CHAPTERS[ch]["notes"])
        bot.answer_callback_query(call.id)
        return

    if data.startswith("formulas_"):
        ch = int(data.split("_")[1])
        bot.send_message(chat_id, CHAPTERS[ch]["formulas"])
        bot.answer_callback_query(call.id)
        return

    if data.startswith("questions_"):
        ch = int(data.split("_")[1])
        q_state[chat_id] = {"chapter": ch, "index": 0, "show_answer": False}
        send_question(chat_id, msg_id, hard=False)
        bot.answer_callback_query(call.id)
        return

    if data.startswith("hardq_"):
        ch = int(data.split("_")[1])
        hard_q_state[chat_id] = {"chapter": ch, "index": 0, "show_answer": False}
        send_question(chat_id, msg_id, hard=True)
        bot.answer_callback_query(call.id)
        return

    if data.startswith("show_ans_"):
        hard_flag = int(data.split("_")[2])
        state = hard_q_state.get(chat_id) if hard_flag else q_state.get(chat_id)
        if not state:
            return
        state["show_answer"] = True
        send_question(chat_id, msg_id, hard=bool(hard_flag))
        bot.answer_callback_query(call.id)
        return

    if data.startswith("next_q_"):
        hard_flag = int(data.split("_")[2])
        state = hard_q_state.get(chat_id) if hard_flag else q_state.get(chat_id)
        if not state:
            return
        ch = state["chapter"]
        max_len = len(CHAPTERS[ch]["hard_questions"]) if hard_flag else len(CHAPTERS[ch]["questions"])
        if state["index"] < max_len - 1:
            state["index"] += 1
            state["show_answer"] = False
            send_question(chat_id, msg_id, hard=bool(hard_flag))
        else:
            bot.answer_callback_query(call.id, "این آخرین سؤال بود!")
        return

    if data.startswith("prev_q_"):
        hard_flag = int(data.split("_")[2])
        state = hard_q_state.get(chat_id) if hard_flag else q_state.get(chat_id)
        if not state:
            return
        if state["index"] > 0:
            state["index"] -= 1
            state["show_answer"] = False
            send_question(chat_id, msg_id, hard=bool(hard_flag))
        else:
            bot.answer_callback_query(call.id, "این اولین سؤال بود!")
        return

    if data.startswith("hard_"):
        ch = int(data.split("_")[1])
        bot.edit_message_text(f"🔥 سؤالات سخت فصل {ch}:", chat_id=chat_id, message_id=msg_id, reply_markup=hard_menu(ch))
        bot.answer_callback_query(call.id)
        return

    if data.startswith("quiz_"):
        ch = int(data.split("_")[1])
        quiz_state[chat_id] = {"chapter": ch, "index": 0, "score": 0}
        send_quiz_question(chat_id, msg_id, hard=False)
        bot.answer_callback_query(call.id)
        return

    if data.startswith("hardquiz_"):
        ch = int(data.split("_")[1])
        hard_quiz_state[chat_id] = {"chapter": ch, "index": 0, "score": 0}
        send_quiz_question(chat_id, msg_id, hard=True)
        bot.answer_callback_query(call.id)
        return

    if data.startswith("answer_"):
        chosen = int(data.split("_")[1])
        state = quiz_state.get(chat_id)
        if not state:
            return
        ch = state["chapter"]
        idx = state["index"]
        q, opts, correct, hint = CHAPTERS[ch]["quiz"][idx]

        if chosen == correct:
            state["score"] += 1
            feedback = f"✅ درست! جواب صحیح: {opts[correct]}"
        else:
            feedback = f"❌ اشتباه!\nجواب صحیح: {opts[correct]}\n\n💡 راهنما: {hint}"

        state["index"] += 1
        if state["index"] < len(CHAPTERS[ch]["quiz"]):
            bot.edit_message_text(f"{feedback}\n\n➡️ سؤال بعدی...", chat_id=chat_id, message_id=msg_id)
            send_quiz_question(chat_id, None, hard=False)
        else:
            score = state["score"]
            total = len(CHAPTERS[ch]["quiz"])
            bot.edit_message_text(f"{feedback}\n\n🎉 کوییز تموم شد!\nامتیاز تو: {score} از {total}", chat_id=chat_id, message_id=msg_id)
            del quiz_state[chat_id]
        bot.answer_callback_query(call.id)
        return

    if data.startswith("hanswer_"):
        chosen = int(data.split("_")[1])
        state = hard_quiz_state.get(chat_id)
        if not state:
            return
        ch = state["chapter"]
        idx = state["index"]
        q, opts, correct, hint = CHAPTERS[ch]["hard_quiz"][idx]

        if chosen == correct:
            state["score"] += 1
            feedback = f"✅ درست! جواب صحیح: {opts[correct]}"
        else:
            feedback = f"❌ اشتباه!\nجواب صحیح: {opts[correct]}\n\n💡 راهنما: {hint}"

        state["index"] += 1
        if state["index"] < len(CHAPTERS[ch]["hard_quiz"]):
            bot.edit_message_text(f"{feedback}\n\n➡️ سؤال بعدی...", chat_id=chat_id, message_id=msg_id)
            send_quiz_question(chat_id, None, hard=True)
        else:
            score = state["score"]
            total = len(CHAPTERS[ch]["hard_quiz"])
            bot.edit_message_text(f"{feedback}\n\n🎉 کوییز سخت تموم شد!\nامتیاز تو: {score} از {total}", chat_id=chat_id, message_id=msg_id)
            del hard_quiz_state[chat_id]
        bot.answer_callback_query(call.id)
        return

def send_question(chat_id, edit_msg_id, hard=False):
    state = hard_q_state.get(chat_id) if hard else q_state.get(chat_id)
    if not state:
        return
    ch = state["chapter"]
    idx = state["index"]
    data_list = CHAPTERS[ch]["hard_questions"] if hard else CHAPTERS[ch]["questions"]
    q, a, exp = data_list[idx]
    total = len(data_list)
    show = state["show_answer"]

    text = f"📝 سؤال {idx+1} از {total}:\n\n{q}"
    if show:
        text += f"\n\n✅ جواب: {a}\n\n💡 توضیح: {exp}"

    kb = InlineKeyboardMarkup(row_width=2)
    if not show:
        kb.add(InlineKeyboardButton("🔑 دیدن جواب", callback_data=f"show_ans_0_{1 if hard else 0}"))
    kb.add(
        InlineKeyboardButton("⬅️ سؤال قبلی", callback_data=f"prev_q_0_{1 if hard else 0}"),
        InlineKeyboardButton("➡️ سؤال بعدی", callback_data=f"next_q_0_{1 if hard else 0}"),
    )
    if hard:
        kb.add(InlineKeyboardButton("🔙 بازگشت", callback_data=f"hard_{ch}"))
    else:
        kb.add(InlineKeyboardButton("🔙 بازگشت", callback_data=f"chapter_{ch}"))

    if edit_msg_id:
        bot.edit_message_text(text, chat_id=chat_id, message_id=edit_msg_id, reply_markup=kb)
    else:
        bot.send_message(chat_id, text, reply_markup=kb)

def send_quiz_question(chat_id, edit_msg_id, hard=False):
    if hard:
        state = hard_quiz_state.get(chat_id)
        if not state: return
        ch = state["chapter"]; idx = state["index"]
        q, opts, correct, hint = CHAPTERS[ch]["hard_quiz"][idx]
        prefix = "hanswer_"; total = len(CHAPTERS[ch]["hard_quiz"])
    else:
        state = quiz_state.get(chat_id)
        if not state: return
        ch = state["chapter"]; idx = state["index"]
        q, opts, correct, hint = CHAPTERS[ch]["quiz"][idx]
        prefix = "answer_"; total = len(CHAPTERS[ch]["quiz"])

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
