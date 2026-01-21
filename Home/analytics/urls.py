from django.urls import path
from . import views

urlpatterns = [
    path('overview/', views.analytics_overview, name='analytics_overview'),
    path('platform/', views.platform_analytics, name='platform_analytics'),
    path('content/', views.content_performance, name='content_performance'),
    path('hashtags/', views.hashtag_analytics, name='hashtag_analytics'),
    path('growth/', views.user_growth, name='user_growth'),
]
