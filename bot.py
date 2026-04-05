import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

TOKEN = os.environ["BOT_TOKEN"]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    chat = update.effective_chat

    lines = [
        "👤 <b>Ваш ID:</b>",
        f"  <code>{user.id}</code>",
        "",
        f"  Имя: {user.first_name or '—'}",
        f"  Фамилия: {user.last_name or '—'}",
        f"  Username: @{user.username}" if user.username else "  Username: —",
    ]

    if chat.type != "private":
        lines += [
            "",
            "💬 <b>Этот чат:</b>",
            f"  ID: <code>{chat.id}</code>",
            f"  Тип: {chat.type}",
            f"  Название: {chat.title or '—'}",
        ]

    await update.message.reply_text("\n".join(lines), parse_mode="HTML")


async def handle_forward(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    msg = update.message

    # Пересланное сообщение от пользователя
    if msg.forward_origin:
        origin = msg.forward_origin
        origin_type = origin.type

        if origin_type == "user":
            sender = origin.sender_user
            lines = [
                "📨 <b>Пересланное сообщение от пользователя:</b>",
                f"  ID: <code>{sender.id}</code>",
                f"  Имя: {sender.first_name or '—'}",
                f"  Username: @{sender.username}" if sender.username else "  Username: —",
            ]
        elif origin_type == "chat":
            chat = origin.sender_chat
            lines = [
                "📨 <b>Пересланное сообщение из чата:</b>",
                f"  ID: <code>{chat.id}</code>",
                f"  Название: {chat.title or '—'}",
                f"  Тип: {chat.type}",
            ]
        elif origin_type == "channel":
            chat = origin.chat
            lines = [
                "📨 <b>Пересланное из канала:</b>",
                f"  ID: <code>{chat.id}</code>",
                f"  Название: {chat.title or '—'}",
            ]
        elif origin_type == "hidden_user":
            lines = [
                "📨 <b>Пересланное сообщение:</b>",
                f"  Имя: {origin.sender_user_name}",
                "  ⚠️ Пользователь скрыл свой аккаунт — ID недоступен.",
            ]
        else:
            lines = ["📨 Не удалось определить источник пересланного сообщения."]

        await msg.reply_text("\n".join(lines), parse_mode="HTML")
        return

    # Обычное сообщение (не команда, не форвард) — подсказка
    await msg.reply_text(
        "Отправьте /start чтобы узнать свой ID,\n"
        "или перешлите мне сообщение — я покажу ID отправителя.",
    )


def main() -> None:
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id", start))
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_forward))
    logger.info("Бот запущен")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
