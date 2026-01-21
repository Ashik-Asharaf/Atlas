from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('core.urls')),
    path('api/posts/', include('posts.urls')),
    path('api/scheduling/', include('scheduling.urls')),
    path('api/analytics/', include('analytics.urls')),
    path('', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    path('login/', TemplateView.as_view(template_name='login.html'), name='login_page'),
    path('connections/', TemplateView.as_view(template_name='connections.html'), name='connections'),
    path('create-post/', TemplateView.as_view(template_name='create-post.html'), name='create_post'),
    path('posts/', TemplateView.as_view(template_name='posts.html'), name='posts_page'),
    path('schedule/', TemplateView.as_view(template_name='schedule.html'), name='schedule_page'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
