from django.db import models
from django.contrib.auth.models import User
from posts.models import Post
from core.models import SocialPlatform
from django.utils import timezone
import pytz

class ScheduledPost(models.Model):
    FREQUENCY_CHOICES = [
        ('once', 'Once'),
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
    ]
    
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='schedules')
    platforms = models.ManyToManyField(SocialPlatform)
    scheduled_time = models.DateTimeField()
    timezone = models.CharField(max_length=50, default='UTC')
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES, default='once')
    is_active = models.BooleanField(default=True)
    is_processed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Schedule for {self.post.id} at {self.scheduled_time}"
    
    def is_due(self):
        return self.scheduled_time <= timezone.now() and not self.is_processed

class OptimalPostingTime(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='optimal_times')
    platform = models.ForeignKey(SocialPlatform, on_delete=models.CASCADE)
    day_of_week = models.IntegerField()  # 0 = Monday, 6 = Sunday
    hour = models.IntegerField()  # 0-23
    engagement_score = models.FloatField(default=0.0)
    sample_size = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'platform', 'day_of_week', 'hour']
        indexes = [
            models.Index(fields=['user', 'platform', 'day_of_week']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.platform.display_name} - {self.get_day_display()} {self.hour}:00"

class PromotionCampaign(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('paused', 'Paused'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='promotion_campaigns')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    platforms = models.ManyToManyField(SocialPlatform)
    posts = models.ManyToManyField(Post, related_name='promotion_campaigns')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    budget = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    spent = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField(null=True, blank=True)
    target_audience = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.user.username}"
