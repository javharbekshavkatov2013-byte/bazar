import os
import json
import uuid
import edge_tts
from google import genai
from google.genai import types
from config import GEMINI_API_KEY

# Gemini klientini sozlaymiz
client = genai.Client(api_key=GEMINI_API_KEY)

async def process_audio_and_translate(file_path: str) -> dict:
    """
    Ovozli xabarni Gemini'ga yuborib, uning qaysi tilda ekanligini aniqlash 
    va kerakli tilga (O'zbek yoki Arab) tarjima qilish.
    """
    try:
        # Faylni Gemini API'ga yuklaymiz
        audio_file = client.files.upload(file=file_path, config={'mime_type': 'audio/ogg'})
        
        prompt = """
        You are a professional interpreter for Hajj and Umrah pilgrims. 
        Your task is to listen to the provided audio, detect whether it is in Uzbek or Arabic.
        If it's in Uzbek, translate the spoken text into Arabic.
        If it's in Arabic, translate the spoken text into Uzbek.
        
        CRITICAL: Do not translate proper names of people (e.g., Shavkat, Ahmad, etc.). 
        Keep names exactly as they are pronounced, only transliterating them to the target script if necessary.
        
        Return ONLY a JSON response in the following format:
        {
            "detected_lang": "uz|ar",
            "original_text": "the text you heard",
            "translated_text": "your translation"
        }
        """
        
        # Yangi GenAI SDK yordamida generatsiya
        response = client.models.generate_content(
            model='gemini-flash-latest',
            contents=[prompt, audio_file],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.1,
            )
        )
        
        # O'chirishni esdan chiqarmaymiz (joy egallamasligi uchun)
        client.files.delete(name=audio_file.name)
        
        # Natijani JSON ko'rinishida qaytaramiz
        with open("debug_api.txt", "a", encoding="utf-8") as f:
            f.write(f"SUCCESS: {response.text}\n")
        return json.loads(response.text)
        
    except Exception as e:
        import traceback
        with open("debug_api.txt", "a", encoding="utf-8") as f:
            f.write(f"ERROR: {str(e)}\n{traceback.format_exc()}\n")
        print(f"Gemini API xatosi: {e}")
        return None

async def text_to_speech(text: str, lang: str) -> str:
    """
    Tarjima qilingan matnni ovozga aylantirish (edge-tts yordamida).
    Ovoz faylini yaratib, uning yo'lini qaytaradi.
    """
    try:
        # Tilga qarab ovozni tanlaymiz
        if lang == "uz":
            voice = "uz-UZ-MadinaNeural" # O'zbekcha ayol ovozi
        elif lang == "ar":
            voice = "ar-SA-HamedNeural"  # Arabcha erkak ovozi (Saudiya)
        else:
            voice = "en-US-AriaNeural"
            
        output_file = f"temp_voice_{uuid.uuid4().hex}.ogg"
        
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_file)
        
        return output_file
    except Exception as e:
        print(f"TTS xatosi: {e}")
        return None
