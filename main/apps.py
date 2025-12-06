# main/apps.py
from django.apps import AppConfig


class MainConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'main'
    
    # ← УДАЛИ ВСЁ, ЧТО НИЖЕ, ЕСЛИ ТАМ ЕСТЬ import signals!
    # def ready(self):
    #     import main.signals  # ← ЭТУ СТРОКУ УДАЛИ!