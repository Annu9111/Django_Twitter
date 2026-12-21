
from django.urls import path, include
from . import views

urlpatterns = [
    # Home
    path('', views.index, name='index'),

    # Tweets
    path('list/', views.tweet_list, name='tweet_list'),
    path('create/', views.tweet_create, name='tweet_create'),
    path('edit/<int:tweet_id>/', views.tweet_edit, name='tweet_edit'),
    path('delete/<int:tweet_id>/', views.tweet_delete, name='tweet_delete'),

    # User registration
    path('register/', views.register, name='register'),

    # Login, logout and password management
    path('accounts/', include('django.contrib.auth.urls')),
]
