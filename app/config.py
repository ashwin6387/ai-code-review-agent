import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")

BASE_REPO_DIR = "repos"
OUTPUT_DIR = "outputs"
MAX_CHUNK_LINES = 120
SUPPORTED_EXTENSIONS = [".py", ".js", ".ts"]