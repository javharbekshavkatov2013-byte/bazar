from google import genai
from config import GEMINI_API_KEY
import os

# Ensure we are in the right directory to load .env
os.chdir(r"c:\Users\User\Desktop\Haj-Umra")

client = genai.Client(api_key=GEMINI_API_KEY)

print("Checking gemini-2.5-flash...")
try:
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents="Hi"
    )
    print(f"Success with 2.5: {response.text}")
except Exception as e:
    print(f"Failed with 2.5: {e}")

print("\nChecking gemini-2.0-flash...")
try:
    response = client.models.generate_content(
        model='gemini-2.0-flash',
        contents="Hi"
    )
    print(f"Success with 2.0: {response.text}")
except Exception as e:
    print(f"Failed with 2.0: {e}")

print("\nChecking gemini-1.5-flash...")
try:
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents="Hi"
    )
    print(f"Success with 1.5: {response.text}")
except Exception as e:
    print(f"Failed with 1.5: {e}")
