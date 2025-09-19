import os
import re
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

# Резервный токен, если переменная окружения и файл не заданы
BOT_TOKEN_FALLBACK = "7174287534:AAHWG5SraIzlslaUrCjaSJUC1rGeeAkiHRA"

# Нормализуем текст: нижний регистр, убираем пробелы и пунктуацию по краям
def normalize(text: str) -> str:
    t = text.lower().strip()
    t = re.sub(r'^[^\wа-яё]+|[^\wа-яё]+$', '', t, flags=re.IGNORECASE)
    return t

async def reply_logic(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return

    text = normalize(update.message.text)

    if text == "да":
        await update.message.reply_text("пизда")
    elif text == "нет":
        await update.message.reply_text("минет")

def load_token() -> str:
    """Возвращает токен бота из переменной окружения или из файла bot_token.txt."""
    token = os.getenv("BOT_TOKEN")
    if token:
        return token.strip()

    possible_file = os.path.join(os.path.dirname(__file__), "bot_token.txt")
    if os.path.exists(possible_file):
        try:
            with open(possible_file, "r", encoding="utf-8") as f:
                token_from_file = f.read().strip()
                if token_from_file:
                    return token_from_file
        except OSError:
            pass

    if BOT_TOKEN_FALLBACK:
        return BOT_TOKEN_FALLBACK

    raise RuntimeError(
        "Токен не найден. Установите переменную окружения BOT_TOKEN или "
        "создайте файл bot_token.txt рядом со скриптом и поместите в него токен."
    )

def main():
    token = load_token()

    app = Application.builder().token(token).build()

    # Все текстовые сообщения, кроме команд
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_logic))

    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()