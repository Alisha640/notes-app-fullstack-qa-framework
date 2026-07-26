from dotenv import load_dotenv
import os

load_dotenv()

NOTES_USER_EMAIL = os.getenv('NOTES_USER_EMAIL')
NOTES_USER_PASSWORD = os.getenv('NOTES_USER_PASSWORD')
NOTES_API_PASSWORD = os.getenv('NOTES_API_PASSWORD')

# BASE URL
NOTES_APP_URL = 'https://practice.expandtesting.com/notes/app'
NOTES_API_URL = 'https://practice.expandtesting.com/notes/api'
SHADOW_DOM_PAGE = 'https://practice.expandtesting.com/shadowdom'

NOTES_APP_LOGIN_URL = f'{NOTES_APP_URL}/login'
NOTES_API_REGISTER_URL = f'{NOTES_API_URL}/users/register'
NOTES_API_LOGIN_URL = f'{NOTES_API_URL}/users/login'
NOTES_API_NOTES_URL = f'{NOTES_API_URL}/notes'