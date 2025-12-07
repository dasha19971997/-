import telebot
from telebot import types

BOT_TOKEN = "8378727350:AAHWLwNFK43h0rRzK5JeH6A0A0bM-vYplfM"
bot = telebot.TeleBot(BOT_TOKEN)

def send_main_menu(chat_id):
    text = (
        "👋 Привет!\n"
        "Я — SavaBot, помощник фотографа Никиты 📸\n\n"
        "Здесь можно быстро посмотреть примеры съёмок, "
        "узнать цены и даже записаться на фотосессию 😎\n\n"
        "Выбирай раздел 👇"
    )

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row(
        types.KeyboardButton("📸 Портфолио"),
        types.KeyboardButton("💰 Услуги и цены")
    )
    markup.row(
        types.KeyboardButton("🗓 Записаться"),
        types.KeyboardButton("🕸 Контакты")
    )
    markup.add(types.KeyboardButton("🔄 Обновить меню"))
    bot.send_message(chat_id, text, reply_markup=markup)


@bot.message_handler(commands=['start'])
def start(message):
    send_main_menu(message.chat.id)


@bot.message_handler(commands=['update'])
def update(message):
    send_main_menu(message.chat.id)


@bot.message_handler(func=lambda m: m.text == "🔄 Обновить меню")
def update_button(message):
    send_main_menu(message.chat.id)


@bot.message_handler(func=lambda m: m.text == "📸 Портфолио")
def open_portfolio(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            text="Открыть портфолио 📷",
            web_app=types.WebAppInfo("https://dasha19971997.github.io/photo-portfolio-webphoto-portfolio-web/")
        )
    )
    bot.send_message(message.chat.id,
        "📸 Моё портфолио — открой мини‑приложение прямо здесь:",
        reply_markup=markup)


@bot.message_handler(func=lambda m: m.text == "💰 Услуги и цены")
def send_prices(message):
    bot.send_message(
        message.chat.id,
        "💰 Услуги и цены:\n\n"
        "👤 Портрет — от 4000 ₽ (1 час / 15 обработанных кадров)\n"
        "🎤 Репортаж — от 6000 ₽ в час\n"
        "🏎 Авто и спорт — от 5000 ₽ в час\n"
        "🏙 Пейзажи и архитектура — по договорённости\n\n"
        "Хочешь обсудить съёмку? Напиши мне 👉 @photosava"
    )


@bot.message_handler(func=lambda m: m.text == "🗓 Записаться")
def booking(message):
    bot.send_message(
        message.chat.id,
        "Круто, что решил(а) написать — это уже почти начало съёмки!\n"
        "Просто напиши мне дату и формат в личку 👉 @photosava"
    )


@bot.message_handler(func=lambda m: m.text == "🕸 Контакты")
def contacts(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("📱 Telegram", url="https://t.me/photosava"),
        types.InlineKeyboardButton("📘 VK", url="https://vk.com/photosava"),
        types.InlineKeyboardButton("🌐 Сайт", url="https://savagraph.ru")
    )
    bot.send_message(message.chat.id, "Всегда на связи 👋", reply_markup=markup)


print("Бот запущен…")
bot.infinity_polling()