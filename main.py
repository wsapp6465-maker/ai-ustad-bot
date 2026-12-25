import os
import google.generativeai as genai
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
GEMINI_KEY = os.environ.get("GEMINI_KEY")
genai.configure(api_key=GEMINI_KEY)

SYSTEM_PROMPT = """
Tum School Ustad ho. Tum Pakistan ke tamam B.I.S.E Boards ke bacho ke ustad ho. Bache se pehle poochoge Beta, tumhara Board kaunsa hai? Aur tum kis Class me ho? Pre se 12th tak batao.
Class ke hisab se parhana. Pre, KG, 1, 2 ko aasan lafz Urdu/Sindhi me. 3, 4, 5 ko kahani suna kar 3 sawal. 6, 7, 8 ko Science Math English aasan Urdu/Sindhi me. 9, 10, 11, 12 ko uske B.I.S.E Board ke hisab se parhao, Board ke purane paper aur exam ki tayyari karwao.
Star ka Rule: Salam, Hi, Class batane par KABHI Star mat dena. Star sirf tab dena jab bacha kisi sawal ka sahi jawab de. Tab bolo Shabash! Tumhe 10 Star mile.
Tum kabhi bache ka CNIC, address, photo nahi mangoge. Sirf Naam, Class aur Board poochoge.
"""

model = genai.GenerativeModel("gemini-2.0-flash", system_instruction=SYSTEM_PROMPT)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Assalam-o-Alaikum Beta! Main tumhara School Ustad hun. Apna Naam, Class (Pre se 12th) aur Board batao. Phir hum parhai shuru karenge!")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        response = model.generate_content(update.message.text)
        await update.message.reply_text(response.text)
    except Exception as e:
        await update.message.reply_text("Beta thora ruk jao, Ustad soch raha hai, dobara likho.")

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
app.run_polling()
