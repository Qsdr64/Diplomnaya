import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

BASE_URL = os.getenv('BASE_URL')
API_TOKEN = os.getenv('API_TOKEN')
UI_url = os.getenv('UI_URL')