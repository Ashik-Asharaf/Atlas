from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class SocialPlatform(models.Model):
    PLATFORM_CHOICES = [
        ('instagram', 'Instagram'),
        ('linkedin', 'LinkedIn'),
        ('twitter', 'X (Twitter)'),
        ('pinterest', 'Pinterest'),
    ]
    
    name = models.CharField(max_length=20, choices=PLATFORM_CHOICES, unique=True)
    display_name = models.CharField(max_length=50)
    api_endpoint = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.display_name

class SocialAccount(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='social_accounts')
    platform = models.ForeignKey(SocialPlatform, on_delete=models.CASCADE)
    account_id = models.CharField(max_length=100)
    username = models.CharField(max_length=100)
    access_token = models.TextField(blank=True)
    refresh_token = models.TextField(blank=True)
    token_expires_at = models.DateTimeField(null=True, blank=True)
    is_connected = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'platform']
    
    def __str__(self):
        return f"{self.user.username} - {self.platform.display_name}"

class AIContent(models.Model):
    CONTENT_TYPE_CHOICES = [
        ('caption', 'Caption'),
        ('hashtags', 'Hashtags'),
        ('description', 'Description'),
    ]
    
    original_content = models.TextField()
    content_type = models.CharField(max_length=20, choices=CONTENT_TYPE_CHOICES)
    platform = models.ForeignKey(SocialPlatform, on_delete=models.CASCADE)
    generated_content = models.TextField()
    ai_model_used = models.CharField(max_length=50, default='gpt-3.5-turbo')
    tokens_used = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.content_type} for {self.platform.display_name}"

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    ai_credits = models.IntegerField(default=1000)
    timezone = models.CharField(max_length=50, default='UTC')
    default_posting_times = models.JSONField(default=dict)
    auto_hashtag_generation = models.BooleanField(default=True)
    auto_optimal_timing = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} Profile"
