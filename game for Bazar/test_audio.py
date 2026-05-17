import asyncio
import json
import os
from ai_services import process_audio_and_translate

async def test():
    file_name = 'temp_voice_930d022086dc411096a00d2eacc1fe67.ogg'
    if not os.path.exists(file_name):
        print(f"File {file_name} not found!")
        return
    
    print(f"Testing with {file_name}...")
    result = await process_audio_and_translate(file_name)
    print(f"Result: {result}")

if __name__ == "__main__":
    asyncio.run(test())
