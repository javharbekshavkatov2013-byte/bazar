import os
from google import genai
from config import GEMINI_API_KEY

# Ensure we are in the right directory
os.chdir(r"c:\Users\User\Desktop\Haj-Umra")

client = genai.Client(api_key=GEMINI_API_KEY)

models_to_test = ['gemini-2.5-flash', 'gemini-2.0-flash', 'gemini-1.5-flash', 'gemini-1.5-pro']

for model_name in models_to_test:
    print(f"Testing {model_name}...")
    try:
        response = client.models.generate_content(
            model=model_name,
            contents="Say 'OK'"
        )
        print(f"  SUCCESS: {response.text}")
    except Exception as e:
        print(f"  FAILED: {e}")
    print("-" * 20)
