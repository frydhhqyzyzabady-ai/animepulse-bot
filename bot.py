from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "7878532914:AAHI_vs8RK71nQp_XJFkPQM1r9pf3g6-rXw"

CHANNEL_ID = -1003335262084
CHANNEL_LINK = "https://t.me/AnimePulsev"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 عضویت در کانال", url=CHANNEL_LINK)],
        [InlineKeyboardButton("✅ بررسی عضویت", callback_data="check")]
    ]

    await update.message.reply_text(
        "برای دریافت لینک دانلود ابتدا عضو کانال شوید.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    try:
        member = await context.bot.get_chat_member(CHANNEL_ID, user_id)

        if member.status in ["member", "administrator", "creator"]:
            await query.message.reply_text(
                "✅ عضویت شما تایید شد.\n\nلینک دانلود:\nhttps://example.com"
            )
        else:
            await query.answer("❌ هنوز عضو کانال نیستی", show_alert=True)

    except:
        await query.answer("❌ هنوز عضو کانال نیستی", show_alert=True)

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(check, pattern="check"))

print("Bot Started...")
app.run_polling()
