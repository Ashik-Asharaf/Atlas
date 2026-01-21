from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('platforms/', views.social_platforms, name='social_platforms'),
    path('accounts/', views.connected_accounts, name='connected_accounts'),
    path('connect/', views.connect_social_account, name='connect_social_account'),
    path('disconnect/', views.disconnect_social_account, name='disconnect_social_account'),
]
