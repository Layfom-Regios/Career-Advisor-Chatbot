# backend/gemini_client.py

import os
import google.generativeai as genai
from dotenv import load_dotenv
from utils.logger import get_logger

load_dotenv()
logger = get_logger()


class GeminiClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        model_name = os.getenv("MODEL_NAME", "gemini-1.5-flash")

        if not api_key:
            logger.error("GEMINI_API_KEY not found.")
            raise ValueError("GEMINI_API_KEY not found in environment variables.")

        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)

        logger.info(f"Gemini model initialized: {model_name}")

    def generate_response(self, prompt: str) -> str:
        try:
            logger.info("Sending request to Gemini API")

            response = self.model.generate_content(prompt)

            if response and response.text:
                logger.info("Response received successfully from Gemini API")
                return response.text.strip()

            logger.warning("Empty response received from Gemini API")
            return "I couldn't generate a response at the moment. Please try again."

        except Exception as e:
            logger.error(f"Gemini API error: {str(e)}")
            return "An internal error occurred while generating your career advice. Please try again later."