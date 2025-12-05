from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Profile, Anime, Episode
from .forms import UserUpdateForm, ProfileUpdateForm
import os
import shutil
from django.conf import settings
from pathlib import Path
from .models import Comment, Like
from django.http import JsonResponse
from django.views.decorators.http import require_POST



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
    text = request.POST.get("text")

    if text.strip() == "":
        return JsonResponse({"error": "Пустой комментарий"}, status=400)

    Comment.objects.create(anime=anime, user=request.user, text=text)

    return JsonResponse({"success": True})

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


@login_required
def profile(request):
    user = request.user 
    Profile.objects.get_or_create(user=user)
    return render(request, 'main/profile.html', {'user': user})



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
            return redirect('login')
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

        user = User.objects.create_user(username=username, password=password1)
        user.save()

        Profile.objects.get_or_create(user=user)

        messages.success(request, 'Аккаунт создан! Теперь войдите в систему.')
        return redirect('login')

    return render(request, 'main/register.html')


def logout_view(request):
    logout(request)
    return redirect('home')



@login_required
def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()

            avatar_choice = request.POST.get('avatar_choice')

            if avatar_choice:
                src = Path(settings.BASE_DIR, 'main', 'static', 'img', 'avatars', avatar_choice)

                if src.exists():

                    # Удаление старого аватара
                    if profile.avatar and profile.avatar.name != 'avatars/default.png':
                        old_path = Path(settings.MEDIA_ROOT) / profile.avatar.name
                        if old_path.exists():
                            old_path.unlink()

                    dest_rel = f'avatars/{avatar_choice}'
                    dest = Path(settings.MEDIA_ROOT) / dest_rel
                    dest.parent.mkdir(parents=True, exist_ok=True)

                    shutil.copy(src, dest)

                    # Обновляем имя файла
                    profile.avatar.name = dest_rel

            # Сохранение профиля
            profile.save()

            messages.success(request, 'Профиль обновлён!')
            return redirect('profile')

    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=profile)

    return render(request, 'main/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
    })



def profile_detail(request, username):
    user_obj = get_object_or_404(User, username=username)
    Profile.objects.get_or_create(user=user_obj)  
    return render(request, 'main/profile_detail.html', {'user': user_obj})
