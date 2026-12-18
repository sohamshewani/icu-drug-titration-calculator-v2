import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

DB_PATH = os.path.join(BASE_DIR, 'data.db')
LOG_FILE = os.path.join(BASE_DIR, 'logs/app.log')

API_KEY = 'your_api_key_here'
SECRET_KEY = 'your_secret_key_here'