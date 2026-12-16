import os
from dotenv import load_dotenv

load_dotenv()

base_dir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', "sqlite:///" + os.path.join(base_dir, "app.db"))
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-replace-in-production")
    MAIL_SERVER = os.environ.get('MAIL_SERVER', None)
    if MAIL_SERVER:
        MAIL_PORT = int(os.environ.get('MAIL_PORT') or 25)
        MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS') is not None
        MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
        MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
        admins_env = os.environ.get('ADMINS', '')
        ADMINS = [a.strip() for a in admins_env.split(',') if a.strip()]
    else:
        MAIL_PORT = None
        MAIL_USE_TLS = False
        MAIL_USERNAME = None
        MAIL_PASSWORD = None
        ADMINS = []

    domains_env = os.environ.get('DOMAINS', '')
    DOMAINS = [d.strip() for d in domains_env.split(',') if d.strip()] or [
        "http://127.0.0.1:5000",
        "http://localhost:5000",
    ]

    ITEMS_PER_PAGE = 24
    MESSAGES_PER_CHAT = 20

    LANGUAGES = ['en', 'es', 'ru', 'ur', 'ar']
    ELASTICSEARCH_URL = os.environ.get("ELASTICSEARCH_URL", None)
    REDIS_URL = os.environ.get('REDIS_URL', None)