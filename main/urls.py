from django.contrib import admin
from django.urls import path, include
from . import views
from .views import add_comment, toggle_like
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.home, name='home'),
    path('catalog/', views.catalog, name='catalog'),
    path('anime/<int:pk>/', views.anime_detail, name='anime_detail'),
    path('anime/<int:pk>/episode/<int:episode_num>/', views.anime_detail, name='anime_episode'),

    path('profile/', views.profile, name='profile'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('user/<str:username>/', views.profile_detail, name='profile_detail'),
    path('about/', views.about, name='about'),
    path("anime/<int:anime_id>/comment/", add_comment, name="add_comment"),
    path("comment/<int:comment_id>/like/", toggle_like, name="toggle_like"),
    path('profile/<int:anime_id>/episode/<int:episode_number>/', views.prfile_detail, name='prfile_detail'),
]




