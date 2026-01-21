from django.urls import path
from . import views

urlpatterns = [
    path('schedule/', views.create_schedule, name='create_schedule'),
    path('list/', views.schedule_list, name='schedule_list'),
    path('optimal-times/', views.optimal_times, name='optimal_times'),
    path('campaigns/', views.promotion_campaigns, name='promotion_campaigns'),
]
