import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.enums import ParseMode

from config import BOT_TOKEN
from utils.logger import setup_logger
from handlers.core import start, help
from handlers.download import youtube, tiktok, instagram, vk
from handlers.ads import show_ads, ad_actions

# Настройка логгера
setup_logger()
logger = logging.getLogger(__name__)

async def main() -> None:
    """Основная функция запуска бота"""
    
    # Инициализация бота
    bot = Bot(token=BOT_TOKEN, parse_mode=ParseMode.HTML)
    dp = Dispatcher()
    
    # Подключение обработчиков команд
    dp.message.register(start.handle_start, Command(commands=["start"]))
    dp.message.register(help.handle_help, Command(commands=["help"]))
    
    # Подключение обработчиков ссылок
    dp.message.register(youtube.handle_youtube_link, 
                       lambda msg: "youtube.com" in msg.text or "youtu.be" in msg.text)
    dp.message.register(tiktok.handle_tiktok_link, 
                       lambda msg: "tiktok.com" in msg.text)
    dp.message.register(instagram.handle_instagram_link, 
                       lambda msg: "instagram.com" in msg.text)
    dp.message.register(vk.handle_vk_link, 
                       lambda msg: "vk.com" in msg.text)
    
    # Подключение обработчиков рекламы
    dp.callback_query.register(ad_actions.handle_ad_click, 
                              lambda cb: cb.data.startswith("ad_"))
    
    # Запуск бота
    logger.info("Бот запущен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())