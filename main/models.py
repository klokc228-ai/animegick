# main/models.py
from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import post_save


class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    # Загруженный пользователем аватар (через форму загрузки)
    avatar = models.ImageField(
        upload_to='avatars/uploaded/',
        default='avatars/default.png',
        blank=True,
        null=True
    )

    # Выбранный из галереи (статический аватар)
    # Храним только имя файла: "1.png", "avatar5.png" и т.д.
    avatar_preset = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Имя файла из static/img/avatars/ (например: 1.png)"
    )

    bio = models.TextField(
        blank=True,
        null=True,
        default='Пока ничего не рассказал о себе'
    )

    fav_genres = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        default='Не выбрано'
    )

    def __str__(self):
        return f"Профиль {self.user.username}"

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'


# ──────────────────────────────────────────────────────────────
# СИГНАЛЫ — создают и сохраняют профиль автоматически
# ──────────────────────────────────────────────────────────────

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Создаёт профиль при создании нового пользователя
    """
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """
    Сохраняет профиль при сохранении пользователя (на случай изменений)
    """
    # Проверяем, есть ли уже профиль
    if hasattr(instance, 'profile'):
        instance.profile.save()
    # Если профиля нет (редко, но может быть), создаём
    else:
        Profile.objects.create(user=instance)


# ──────────────────────────────────────────────────────────────
# Остальные модели
# ──────────────────────────────────────────────────────────────

class Anime(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    cover = models.ImageField(upload_to='covers/', blank=True, null=True)
    year = models.CharField(max_length=10, blank=True)
    genre = models.CharField(max_length=100, blank=True)
    episodes_count = models.IntegerField(default=1)
    video_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title


class Episode(models.Model):
    anime = models.ForeignKey(Anime, related_name='anime_episodes', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    number = models.PositiveIntegerField(default=1)
    video = models.FileField(upload_to='anime_videos/', blank=True, null=True)

    class Meta:
        ordering = ['number']
        verbose_name = 'Эпизод'
        verbose_name_plural = 'Эпизоды'

    def __str__(self):
        return f"{self.anime.title} — Серия {self.number}"


class Comment(models.Model):
    anime = models.ForeignKey(Anime, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    def likes_count(self):
        return self.likes.count()

    def __str__(self):
        return f"Комментарий от {self.user.username} к {self.anime.title}"


class Like(models.Model):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('comment', 'user')
        verbose_name = 'Лайк'
        verbose_name_plural = 'Лайки'

    def __str__(self):
        return f"{self.user.username} лайкнул {self.comment.id}"