# main/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Profile, Anime, Episode, Comment, Like
from .forms import UserUpdateForm, ProfileUpdateForm
import os
from django.http import JsonResponse
from django.views.decorators.http import require_POST


# === ЛАЙКИ И КОММЕНТАРИИ ===
@login_required
@require_POST
def toggle_like(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    user = request.user

    like, created = Like.objects.get_or_create(comment=comment, user=user)
    if not created:
        like.delete()
        status = "unliked"
    else:
        status = "liked"

    return JsonResponse({
        "status": status,
        "likes_count": comment.likes_count()
    })


@login_required
@require_POST
def add_comment(request, anime_id):
    anime = get_object_or_404(Anime, id=anime_id)
    text = request.POST.get("text", "").strip()

    if not text:
        return JsonResponse({"error": "Пустой комментарий"}, status=400)

    Comment.objects.create(anime=anime, user=request.user, text=text)
    return JsonResponse({"success": True})


# === СТРАНИЦЫ ===
def catalog(request):
    animes = Anime.objects.all()
    return render(request, 'main/catalog.html', {'animes': animes})


def anime_detail(request, pk):
    anime = get_object_or_404(Anime, pk=pk)
    return render(request, 'main/anime_detail.html', {'anime': anime})


def about(request):
    return render(request, 'main/about.html')


def home(request):
    return render(request, 'main/home.html')


# === ПРОФИЛЬ ===
@login_required
def profile(request):
    # Профиль уже гарантированно существует благодаря сигналам
    return render(request, 'main/profile.html', {'user': request.user})


# === АВТОРИЗАЦИЯ ===
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('profile')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль')
    return render(request, 'main/login.html')


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, 'Пароли не совпадают')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Это имя уже занято')
            return redirect('register')

        # Создаём пользователя — профиль создастся автоматически через сигналы!
        user = User.objects.create_user(username=username, password=password1)
        # НИКАКИХ Profile.objects.create / get_or_create ЗДЕСЬ НЕ НУЖНО!

        messages.success(request, 'Аккаунт успешно создан! Войдите в систему.')
        return redirect('login')

    return render(request, 'main/register.html')


def logout_view(request):
    logout(request)
    return redirect('home')


# === РЕДАКТИРОВАНИЕ ПРОФИЛЯ (с аватарами из галереи и загрузкой) ===
@login_required
def edit_profile(request):
    profile = request.user.profile  # уже существует благодаря сигналам

    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()  # сохраняет bio и загруженный аватар (если был)

            avatar_choice = request.POST.get('avatar_choice', '').strip()

            if avatar_choice:
                # Выбран аватар из галереи
                if profile.avatar and profile.avatar.name != 'avatars/default.png':
                    if os.path.isfile(profile.avatar.path):
                        os.remove(profile.avatar.path)
                    profile.avatar = None

                profile.avatar_preset = avatar_choice
            else:
                # Если загрузили свой аватар — сбрасываем пресет
                if 'avatar' in request.FILES:
                    profile.avatar_preset = None

            profile.save()
            messages.success(request, 'Профиль успешно обновлён!')
            return redirect('profile')

    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=profile)

    return render(request, 'main/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
    })


# === ПРОСМОТР ЧУЖОГО ПРОФИЛЯ ===
def profile_detail(request, username):
    user_obj = get_object_or_404(User, username=username)
    # Профиль гарантированно существует
    return render(request, 'main/profile_detail.html', {'user': user_obj})


def prfile_detail(request, anime_id, episode_number):
    anime = get_object_or_404(Anime, id=anime_id)
    episode = get_object_or_404(Episode, anime=anime, number=episode_number)
    return render(request, 'main/profile_detail.html', {'anime': anime, 'episode': episode})