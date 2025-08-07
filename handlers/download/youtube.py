import yt_dlp
from aiogram import types
from aiogram.utils.chat_action import ChatActionSender
from config import config
import os
from uuid import uuid4

async def handle_youtube_link(message: types.Message):
    url = message.text
    
    # Создаем временную папку если ее нет
    os.makedirs(config.TEMP_DIR, exist_ok=True)
    
    async with ChatActionSender.upload_video(chat_id=message.chat.id, bot=message.bot):
        try:
            # Настройки загрузки
            ydl_opts = {
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
                'outtmpl': f'{config.TEMP_DIR}/{uuid4()}.%(ext)s',
                'quiet': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                file_path = ydl.prepare_filename(info)
                
                # Отправка видео пользователю
                with open(file_path, 'rb') as video_file:
                    await message.answer_video(
                        video=types.BufferedInputFile(
                            video_file.read(),
                            filename=os.path.basename(file_path)
                        ),
                        caption=f"🎬 {info.get('title', 'Видео с YouTube')}"
                    )
            
        except Exception as e:
            await message.answer(f"Ошибка при загрузке видео: {str(e)}")
        finally:
            # Удаление временного файла
            if 'file_path' in locals() and os.path.exists(file_path):
                os.remove(file_path)