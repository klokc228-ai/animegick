"""
Django settings for animegick project.
"""

from pathlib import Path
import os
from django.utils.translation import gettext_lazy as _

# === БАЗОВЫЕ НАСТРОЙКИ ===
BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-w+x-=82&eh%=o4_8+96qv#yz)t3rf+f*rsk=u*&k3m&g0lk099'
DEBUG = True
ALLOWED_HOSTS = []

# === ПРИЛОЖЕНИЯ ===
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'main.apps.MainConfig',
]

# === ПРОМЕЖУТОЧНОЕ ПО — MIDDLEWARE ===
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',   # cookie / login
    'django.middleware.locale.LocaleMiddleware',              # 🌍 мультиязычность
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware', # auth system
    'django.contrib.messages.middleware.MessageMiddleware',    # admin messages
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# === URL и шаблоны ===
ROOT_URLCONF = 'animegick.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # общая папка с шаблонами
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'animegick.wsgi.application'

# === БАЗА ДАННЫХ ===
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# === ВАЛИДАЦИЯ ПАРОЛЕЙ ===
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# === ЛОКАЛИЗАЦИЯ И ЯЗЫКИ ===
LANGUAGE_CODE = 'ru'        # язык по умолчанию
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True
USE_L10N = True

LANGUAGES = [
    ('ru', _('Русский')),
    ('uk', _('Українська')),
    ('en', _('English')),
]

LOCALE_PATHS = [
    BASE_DIR / 'locale',
]

# === СТАТИКА И МЕДИА ===
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / "main" / "static"]

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# === СЕССИИ ===
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 60 * 60 * 24 * 7  # хранить 7 дней

# === КЛЮЧ ПО УМОЛЧАНИЮ ДЛЯ МОДЕЛЕЙ ===
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
