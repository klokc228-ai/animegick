from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile

# Создание профиля при регистрации нового пользователя
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

# Сохранение профиля при обновлении пользователя
@receiver(post_save, sender=User)
def save_profile(sender, instance, **kwargs):
    # Если профиль существует — сохраняем, иначе создаём
    Profile.objects.get_or_create(user=instance)
    instance.profile.save()