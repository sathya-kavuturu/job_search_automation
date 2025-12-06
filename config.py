import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    
    # Output file
    OUTPUT_FILE = "job_results.csv"

    @staticmethod
    def validate():
        if not any([Config.OPENAI_API_KEY, Config.PERPLEXITY_API_KEY, Config.GROQ_API_KEY, Config.GEMINI_API_KEY]):
            raise ValueError("At least one API key (OPENAI, PERPLEXITY, GROQ, GEMINI) must be set in .env")
