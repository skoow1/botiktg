import telebot
import random
import json
import os
from telebot import types

# Токен бота (получаем из переменных окружения)
TOKEN = os.environ.get('8567268666:AAGJz8_YpcNdTieQnkx5q1aM_uCy-IFvIsk')
bot = telebot.TeleBot(TOKEN)

# Список класса
students = [
    "Дмитриенко Костя",
    "Ларионов Саша",
    "Паташников Саша",
    "Панфилова Юля",
    "Васев Влад",
    "Васев Андрей",
    "Жандорин Дмитрий",
    "Гусаров Глеб",
    "Марков Миша",
    "Шадрина Полина",
    "Егорова Алина",
    "Воробьева Кристина",
    "Буксман Ирина",
    "Маньшин Кирилл",
    "Безруков Кирилл",
    "Штыр Влад",
    "Тигран Синанян",
    "Гостев Егор",
    "Сидоренко Сергей",
    "Бурмистров Дима",
    "Карасев Дима",
    "Лебедев Артем",
    "Лебедев Максим",
    "Видайкин Женя",
    "Света",
    "Мымликова Маргарита",
    "Эдуард Ханагян",
    "Шаполов Саша",
    "Мурзин Вадим",
    "Новоселов Владимир",
    "Озеров Евгений",
]

# Файл для статистики
STATS_FILE = 'stats.json'


def load_stats():
    if os.path.exists(STATS_FILE):
        with open(STATS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        stats = {student: 0 for student in students}
        save_stats(stats)
        return stats


def save_stats(stats):
    with open(STATS_FILE, 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)


def create_keyboard():
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    btn_random = types.InlineKeyboardButton("🎲 Выбрать ученика", callback_data='random')
    btn_stats = types.InlineKeyboardButton("📊 Статистика", callback_data='stats')
    btn_reset = types.InlineKeyboardButton("🔄 Сброс", callback_data='reset')
    keyboard.add(btn_random, btn_stats)
    keyboard.add(btn_reset)
    return keyboard


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🎓 *Школьный генератор*\n\nВыбирай действие:",
        parse_mode="Markdown",
        reply_markup=create_keyboard()
    )


@bot.callback_query_handler(func=lambda call: True)
def handle_call(call):
    stats = load_stats()

    if call.data == 'random':
        chosen = random.choice(students)
        stats[chosen] += 1
        save_stats(stats)

        bot.edit_message_text(
            f"🎲 *Сегодня отвечает:*\n{chosen}\n\n📊 Вызван: {stats[chosen]} раз",
            call.message.chat.id,
            call.message.message_id,
            parse_mode="Markdown",
            reply_markup=create_keyboard()
        )

    elif call.data == 'stats':
        text = "📊 *Статистика:*\n\n"
        sorted_stats = sorted(stats.items(), key=lambda x: x[1], reverse=True)
        for student, count in sorted_stats:
            stars = "⭐" * min(count, 5)
            text += f"{student}: {count} {stars}\n"

        bot.edit_message_text(
            text,
            call.message.chat.id,
            call.message.message_id,
            parse_mode="Markdown",
            reply_markup=create_keyboard()
        )

    elif call.data == 'reset':
        stats = {student: 0 for student in students}
        save_stats(stats)
        bot.edit_message_text(
            "🔄 *Статистика сброшена!*",
            call.message.chat.id,
            call.message.message_id,
            parse_mode="Markdown",
            reply_markup=create_keyboard()
        )

    bot.answer_callback_query(call.id)


# Запуск бота
if __name__ == "__main__":
    print("Бот запущен...")
    bot.infinity_polling()