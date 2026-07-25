from dotenv import load_dotenv
import os

load_dotenv()
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
GEMINI_MODEL_NAME="gemini-2.5-flash"
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
GROQ_MODEL_NAME="qwen/qwen3.6-27b"