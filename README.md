# Telegram ID Bot

Простой бот, который показывает ID пользователя, чата или канала.

## Возможности

- `/start` или `/id` — показывает ваш ID и информацию о чате
- Пересылка сообщения — показывает ID отправителя/канала

## Запуск

### Локально

```bash
pip install -r requirements.txt
export BOT_TOKEN="ваш-токен"
python bot.py
```

### Docker

```bash
docker build -t id-bot .
docker run -e BOT_TOKEN="ваш-токен" id-bot
```

### GitHub Actions (бесплатный хостинг)

1. Fork этот репозиторий
2. Settings → Secrets → Actions → New secret → `BOT_TOKEN`
3. Бот запустится автоматически через workflow

## Получение токена

1. Откройте [@BotFather](https://t.me/BotFather) в Telegram
2. `/newbot` → введите имя и username
3. Скопируйте токен
