import asyncio
import logging
import os
import uuid
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import CommandStart

from config import BOT_TOKEN
from ai_services import process_audio_and_translate, text_to_speech

# Loglashni sozlaymiz
logging.basicConfig(level=logging.INFO)

# Bot va Dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    welcome_text = (
        "Assalomu alaykum! Haj va Umra ziyoratchilari uchun maxsus tarjimon botga xush kelibsiz.\n\n"
        "Menga o'zbek yoki arab tilida ovozli xabar (Voice) yuboring. "
        "Men uni eshitib, ikkinchi tilga o'girib, sizga ovozli xabar va matn shaklida qaytaraman!"
    )
    await message.answer(welcome_text)

@dp.message(F.voice)
async def handle_voice(message: Message):
    processing_msg = await message.answer("🔄 Ovozli xabar qabul qilindi. Tarjima qilinmoqda, kuting...")
    
    voice_file_id = message.voice.file_id
    file_info = await bot.get_file(voice_file_id)
    input_file_path = f"temp_input_{uuid.uuid4().hex}.ogg"
    
    try:
        await bot.download_file(file_info.file_path, input_file_path)
        
        result = await process_audio_and_translate(input_file_path)
        
        if not result:
            await processing_msg.edit_text("❌ Xatolik yuz berdi. Ovozni tushunib bo'lmadi yoki tarjimada xatolik yuz berdi.")
            return
        
        detected_lang = result.get("detected_lang")
        original_text = result.get("original_text")
        translated_text = result.get("translated_text")
        
        target_lang = "ar" if detected_lang == "uz" else "uz"
        lang_name = "Arab" if target_lang == "ar" else "O'zbek"
        
        text_response = (
            f"🗣️ **Asl matn:** {original_text}\n\n"
            f"🌍 **Tarjima ({lang_name} tilida):** {translated_text}"
        )
        
        output_voice_path = await text_to_speech(translated_text, target_lang)
        
        if output_voice_path and os.path.exists(output_voice_path):
            voice_file = FSInputFile(output_voice_path)
            await message.answer_voice(voice=voice_file, caption=text_response, parse_mode="Markdown")
            os.remove(output_voice_path)
            await processing_msg.delete()
        else:
            await processing_msg.edit_text(f"{text_response}\n\n*(Ovozli xabar yaratishda xatolik yuz berdi)*", parse_mode="Markdown")
            
    except Exception as e:
        logging.error(f"Xatolik: {e}")
        await processing_msg.edit_text("❌ Kutilmagan xatolik yuz berdi.")
    finally:
        if os.path.exists(input_file_path):
            os.remove(input_file_path)

async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
