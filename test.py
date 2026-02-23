import os
import sys
import time
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

def validate_api():
    if not API_KEY:
        print("❌ ERROR: GROQ_API_KEY not found in .env")
        sys.exit(1)

    try:
        client = Groq(api_key=API_KEY)

        print("⏳ Sending request to Groq API...")

        start_time = time.time()

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # fast + cost-efficient
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say hello like a senior AI engineer."}
            ],
            temperature=0.5,
            max_tokens=100,
            timeout=10  # ⏱ timeout handling
        )

        end_time = time.time()

        print("\n✅ API RESPONSE:")
        print(response.choices[0].message.content)

        print(f"\n⏱ Response Time: {round(end_time - start_time, 2)} seconds")

    except Exception as e:
        print("\n❌ API ERROR OCCURRED:")
        print(str(e))

        print("\n🔧 DEBUGGING STEPS:")
        print("1. Check if your API key is correct")
        print("2. Ensure .env file is in root directory")
        print("3. Verify internet connection")
        print("4. Try upgrading groq package: pip install --upgrade groq")
        print("5. Check if model name is valid (llama3-8b-8192)")

        sys.exit(1)


if __name__ == "__main__":
    validate_api()