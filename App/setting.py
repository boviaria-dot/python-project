
import os
from pathlib import Path
from dotenv import load_dotenv

# پیدا کردن مسیر اصلی پروژه
BASE_DIR = Path(__file__).resolve().parent.parent

# بارگذاری تمام متغیرهای فایل .env
load_dotenv(BASE_DIR / ".env", override=True)


class Settings:
    def __init__(self):
        # دریافت تمام متغیرهای محیطی
        self._settings = dict(os.environ)

    def get(self, key, default=None):
        # دریافت مقدار یک متغیر
        return self._settings.get(key, default)


# ساخت یک نمونه از تنظیمات
settings = Settings()
