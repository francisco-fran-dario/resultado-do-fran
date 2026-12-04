from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import os

TOKEN = os.environ.get("TOKEN")

JOGOS = """⚽ *RESULTADO DO FRAN*
Jogos grandes de hoje:

Arsenal vs Chelsea - 20h00
Previsão Exata: *2-1* (38%)
2ª opção: 1-1 (24%)

Real Madrid vs Sevilla - 20h30
Previsão Exata: *2-0* (35%)
2ª opção: 3-1 (21%)

Inter vs Juventus - 19h45
Previsão Exata: *1-1* (32%)
2ª opção: 1-0 (26%)
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Olá! Sou o *RESULTADO DO FRAN* ⚽\nEscreve *jogos de hoje*", parse_mode="Markdown")

async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.lower()
    if "jogos" in texto or "hoje" in texto:
        await update.message.reply_text(JOGOS, parse_mode="Markdown")
    else:
        await update.message.reply_text("Escreve *jogos de hoje* para ver as previsões.", parse_mode="Markdown")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))
print("RESULTADO DO FRAN ligado...")
app.run_polling()
