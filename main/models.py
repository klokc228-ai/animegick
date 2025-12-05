from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(
        upload_to='avatars/',
        default='avatars/default.png',
        blank=True,
        null=True
    )
    bio = models.TextField(blank=True, null=True, default='Пока ничего не рассказал о себе 🙃')
    fav_genres = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        default='Не выбрано'
    )

    def __str__(self):
        return f"Профиль {self.user.username}"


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

    def __str__(self):
        return f"{self.anime.title} — Серия {self.number}"


class Comment(models.Model):
    anime = models.ForeignKey(Anime, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    # Подсчёт лайков
    def likes_count(self):
        return self.likes.count()

    def __str__(self):
        return f"Комментарий от {self.user.username} к {self.anime.title}"


class Like(models.Model):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('comment', 'user')  # один лайк от одного юзера

    def __str__(self):
        return f"{self.user.username} лайкнул {self.comment.id}"
