import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.environ.get("8433304359:AAGgp0dvlmcm7yN8eMHAHVQndNAeGxPYrao")
if not BOT_TOKEN:
    raise SystemExit("ERROR: BOT_TOKEN environment variable not set")

def main_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("Fixtures", callback_data="fixtures")],
        [InlineKeyboardButton("Points Table", callback_data="points")],
        [InlineKeyboardButton("Squad", callback_data="squad_menu")],
        [InlineKeyboardButton("Live Show", callback_data="live")],
        [InlineKeyboardButton("Socials", callback_data="socials")]
    ]
    return InlineKeyboardMarkup(keyboard)

def squad_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("Main Team", callback_data="mainteam")],
        [InlineKeyboardButton("Reserve Team", callback_data="reserveteam")],
        [InlineKeyboardButton("Women's Team", callback_data="womensteam")],
        [InlineKeyboardButton("🔙 Back to Main Menu", callback_data="main_menu")]
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📋 *Choose an option below:*",
                                    reply_markup=main_menu_keyboard(),
                                    parse_mode="Markdown")

async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "main_menu":
        await query.edit_message_text("📋 *Choose an option below:*",
                                      reply_markup=main_menu_keyboard(),
                                      parse_mode="Markdown")
        return

    if query.data == "squad_menu":
        await query.edit_message_text("👥 *Select a squad:*",
                                      reply_markup=squad_menu_keyboard(),
                                      parse_mode="Markdown")
        return

    if query.data == "fixtures":
        text = ("*Upcoming Fixtures - East Bengal*\n"
                "📅 8th August 2025 — vs Kalighat SL — Naihati Stadium — 3:00 PM\n"
                "📅 10th August 2025 — vs Indian Air Force — Kishore Bharati Stadium — 7:00 PM\n\n"
                "_Updated regularly._")
        await query.edit_message_text(text=text, parse_mode="Markdown", reply_markup=main_menu_keyboard())
        return

    if query.data == "points":
        text = "*Points Table*\nComing Soon... Stay tuned."
        await query.edit_message_text(text=text, parse_mode="Markdown", reply_markup=main_menu_keyboard())
        return

    if query.data == "live":
        text = ("*Live Show*\nWatch our live shows on YouTube:\n"
                "https://youtube.com/@LalHoludAikya")
        await query.edit_message_text(text=text, parse_mode="Markdown", reply_markup=main_menu_keyboard())
        return

    if query.data == "socials":
        text = ("*Official Social Media Links*\n"
                "🐤 Twitter: @EB_LHA1920\n"
                "📺 YouTube: @Lal HoludAikya\n"
                "📘 Facebook: @lalholudaikya\n"
                "📸 Instagram: @lal_holud_aikya\n\n"
                "#teamaikya #JoyEastBengal")
        await query.edit_message_text(text=text, parse_mode="Markdown", reply_markup=main_menu_keyboard())
        return

    # Squad submenu options
    if query.data == "mainteam":
        text = ("*Main Team Squad - 2025/26 Season*\n\n"
                "*Goalkeepers*: Prabhsukhan Singh Gill, Debjit Majumder, Aaryan Saroha\n\n"
                "*Defenders*: Lalchungnunga, Anwar Ali, Kevin Sibile, Martand Raina, Gursimrat Singh Gill, Mohamad Rakip, Provat Lakra\n\n"
                "*Midfielders*: Miguel Ferreira, Saúl Crespo, Jeakson Singh, Souvik Chakrabarti, Mark Zothanpuia, Ramsanga, Mohammed Rashid\n\n"
                "*Forwards*: Dimitrios Diamantakos, Edmund Lalrindika, David Lalhlansanga, Hamid Ahadad, Naorem Mahesh Singh, Nandha Kumar Sekar, Bipin Singh, Vishnu PV")
        await query.edit_message_text(text=text, parse_mode="Markdown", reply_markup=squad_menu_keyboard())
        return

    if query.data == "reserveteam":
        text = ("*Reserve Team Squad*\n\n*Goalkeepers*: Aditya Patra, Gourab Shaw, Julfikar Gazi\n\n"
                "*Defenders*: Sonam Tsewang, Monotosh Chakladar, Joseph Justine, Suman Dey, Sunil Bathala, Adil Amal, Bikram Pradhan\n\n"
                "*Midfielders*: Sanjib Ghosh, Tanmay Das, Kush Chhetry, Chaku Mandi, Shyamal Besra, Koustav Dutta, Ananthu N.S., Naseeb Rahman, Mohammed Roshal P.P., Vanlalpeka Guite, Sanjoy Oraw, Abhinash Shagolsem, Ajad Saheem T\n\n"
                "*Forwards*: Sayan Banerjee, Jesin T.K., Aman C.K., Andrews Albert, Bijoy Murmu, Monotosh Maji, Muhammad Ashique K, Mohammed Ashiq")
        await query.edit_message_text(text=text, parse_mode="Markdown", reply_markup=squad_menu_keyboard())
        return

    if query.data == "womensteam":
        text = "*Women's Team Squad*\nComing Soon..."
        await query.edit_message_text(text=text, parse_mode="Markdown", reply_markup=squad_menu_keyboard())
        return

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler(["menu","start"], start))
    app.add_handler(CallbackQueryHandler(callback_handler))
    print("Bot is running (polling)...")
    app.run_polling()

if __name__ == "__main__":
    main()
