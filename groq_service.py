from groq import Groq
from config.settings import Settings
from core.logger import get_logger
import time
import random

logger = get_logger(__name__)

class GroqService:
    def __init__(self):
        self.client = Groq(api_key=Settings.GROQ_API_KEY)
        self.max_retries = 3
        self.base_delay = 1

    def _retry_delay(self, attempt):
        return self.base_delay * (2 ** attempt) + random.uniform(0, 0.5)

    def generate_response(self, messages):
        for attempt in range(self.max_retries):
            try:
                start_time = time.time()

                response = self.client.chat.completions.create(
                    model=Settings.MODEL_NAME,
                    messages=messages,
                    temperature=Settings.TEMPERATURE,
                    max_tokens=Settings.MAX_TOKENS,
                    timeout=15
                )

                duration = round(time.time() - start_time, 2)

                content = response.choices[0].message.content

                logger.info(f"Response generated in {duration}s")

                return content

            except Exception as e:
                logger.error(f"Attempt {attempt+1} failed: {str(e)}")

                if attempt < self.max_retries - 1:
                    time.sleep(self._retry_delay(attempt))
                else:
                    return "⚠️ Service temporarily unavailable. Please try again."