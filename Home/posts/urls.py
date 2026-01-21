from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('create/', views.create_post, name='create_post'),
    path('<uuid:post_id>/', views.post_detail, name='post_detail'),
    path('generate-ai/', views.generate_ai_content, name='generate_ai_content'),
    path('schedule/', views.schedule_post, name='schedule_post'),
    path('post-now/', views.post_now, name='post_now'),
]
