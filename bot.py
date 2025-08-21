import logging
from telebot import TeleBot
from apscheduler.schedulers.background import BackgroundScheduler
from config import BOT_TOKEN
from utils.db import ensure_data_files
from handlers import admin as admin_handlers
from handlers import user as user_handlers
from handlers import events as events_handlers
from utils.notifications import schedule_all_future_reminders

logging.basicConfig(level=logging.INFO)
ensure_data_files()

bot = TeleBot(BOT_TOKEN, parse_mode="HTML")
scheduler = BackgroundScheduler()
scheduler.start()

admin_handlers.register(bot, scheduler)
user_handlers.register(bot)
events_handlers.register(bot, scheduler)

@bot.message_handler(commands=['start', 'help'])
def cmd_start(message):
    text = (
        "بوت فعاليات.\n\n"
        "أوامر الأعضاء:\n"
        "• /events — عرض الفعاليات\n"
        "• /register <id> — تسجيل\n"
        "• /unregister <id> — إلغاء\n"
        "• /me — نقاطي ورتبتي\n"
        "• /leaderboard — المتصدرون\n\n"
        "للمشرف: /admin ثم /addevent."
    )
    bot.reply_to(message, text)

schedule_all_future_reminders(bot, scheduler)

if __name__ == "__main__":
    logging.info("Bot started.")
    bot.infinity_polling(skip_pending=True)