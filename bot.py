import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ١. کلیلێ بۆتێ خۆ یێ نوو ل ڤێرێ دانیە
BOT_TOKEN = "8921796518:AAE7DYOjwwz53GqQv3u7WI5iodOBEqJ-K-A"

# ٢. ناڤێ کەنالێ تە
CHANNEL_USERNAME = "@shahw8n"

bot = telebot.TeleBot(BOT_TOKEN)

# داتابەیسەکا بچووک بۆ زکران
azkar_morning = [
    "☀️ (أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ وَالْحَمْدُ لِلَّهِ، لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ).",
    "☀️ (اللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ وَإِلَيْكَ النُّشُورُ).",
    "☀️ آية الكرسي: (اللَّهُ لَا إِلَهَ إِلَّا هُوَ الْحَيُّ الْقَيُّومُ...) [قراءة مرة واحدة لحفظك حتى تمسي]."
]

azkar_evening = [
    "🌙 (أَمْسَيْنَا وَأَمْسَى الْمُلْكُ لِلَّهِ وَالْحَمْدُ لِلَّهِ، لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ).",
    "🌙 (اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ وَإِلَيْكَ الْمَصِيرُ).",
    "🌙 آية الكرسي: (اللَّهُ لَا إِلَهَ إِلَّا هُوَ الْحَيُّ الْقَيُّومُ...) [قراءة مرة واحدة لحفظك حتى تصبح]."
]

# پشکنینا ئەندامبوونا کەنالی
def is_user_joined(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        if member.status in ['member', 'administrator', 'creator']:
            return True
        return False
    except Exception as e:
        print(f"Error checking channel: {e}")
        return True

# پەیاما نەچاری یا کەنالی
def send_join_message(chat_id):
    join_text = (
        "⚠️ پێویستە سەرەتا د کەنالێ مە دا جوین ببی دا بۆت بۆ تە کار کەت!\n\n"
        f"کەنالێ مە: {CHANNEL_USERNAME}\n\n"
        "پاش جوینبوونێ، وەرە ڤێرە و فەرمانا /start لێ بدە. 🚀"
    )
    bot.send_message(chat_id, join_text)

# دروستکردنا مێنویا دوگمەیان
def main_menu():
    markup = InlineKeyboardMarkup()
    markup.row_width = 1
    markup.add(
        InlineKeyboardButton("☀️ زکرێن سپێدێ (اذكار الصباح)", callback_data="morning"),
        InlineKeyboardButton("🌙 زکرێن ئێڤاری (اذكار المساء)", callback_data="evening")
    )
    return markup

# پێشوازی
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    if not is_user_joined(message.from_user.id):
        send_join_message(message.chat.id)
        return
        
    welcome_text = (
        "بخێرهاتی بۆ بۆتێ زکرێن سپێدە و ئێڤاریان! 📿✨\n\n"
        "تکایە ژ دوگمەیێن خوارێ ئەو بەشێ تە ڤێت هەڵبژێره:"
    )
    bot.send_message(message.chat.id, welcome_text, reply_markup=main_menu())

# کۆنتڕۆڵکرنا کلیک ل سەر دوگمەیان (Callback Query)
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if not is_user_joined(call.from_user.id):
        send_join_message(call.message.chat.id)
        return

    if call.data == "morning":
        response = "☀️ *زکرێن سپێدێ (اذكار الصباح):*\n\n"
        for zikr in azkar_morning:
            response += f"{zikr}\n\n"
        response += "┈┈┈┈┈┈┈┈┈┈┈┈┈┈\n"
        
        # زڤڕین بۆ مێنویا سەرەکی
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("🔙 زڤڕین بۆ مێنویا سەرەکی", callback_data="main"))
        
        bot.edit_message_text(response, call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="Markdown")
        
    elif call.data == "evening":
        response = "🌙 *زکرێن ئێڤاری (اذكار المساء):*\n\n"
        for zikr in azkar_evening:
            response += f"{zikr}\n\n"
        response += "┈┈┈┈┈┈┈┈┈┈┈┈┈┈\n"
        
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("🔙 زڤڕین بۆ مێنویا سەرەکی", callback_data="main"))
        
        bot.edit_message_text(response, call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="Markdown")
        
    elif call.data == "main":
        welcome_text = (
            "بخێرهاتی بۆ بۆتێ زکرێن سپێدە و ئێڤاریان! 📿✨\n\n"
            "تکایە ژ دوگمەیێن خوارێ ئەو بەشێ تە ڤێت هەڵبژێره:"
        )
        bot.edit_message_text(welcome_text, call.message.chat.id, call.message.message_id, reply_markup=main_menu())

print("[*] بۆتێ زکران یێ چالاكە...")
bot.infinity_polling()
