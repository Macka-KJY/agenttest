import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # DeepSeek API 配置
    API_KEY = os.getenv("API_KEY", "")
    API_URL = os.getenv("API_URL", "https://api.deepseek.com/v1")
    MODEL_NAME = os.getenv("MODEL_NAME", "deepseek-chat")
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2048"))
    TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
