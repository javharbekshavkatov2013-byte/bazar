import os
from google import genai
from config import GEMINI_API_KEY

os.chdir(r"c:\Users\User\Desktop\Haj-Umra")
client = genai.Client(api_key=GEMINI_API_KEY)

print("Available models:")
try:
    for model in client.models.list():
        print(model)
except Exception as e:
    print(f"Error listing models: {e}")
