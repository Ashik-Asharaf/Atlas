from django.db import models
from django.contrib.auth.models import User
from posts.models import PlatformPost
from core.models import SocialPlatform
from django.utils import timezone
from django.db.models import Sum, Avg, Count

class PlatformAnalytics(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='platform_analytics')
    platform = models.ForeignKey(SocialPlatform, on_delete=models.CASCADE)
    date = models.DateField()
    total_posts = models.IntegerField(default=0)
    successful_posts = models.IntegerField(default=0)
    failed_posts = models.IntegerField(default=0)
    total_reach = models.IntegerField(default=0)
    total_engagement = models.IntegerField(default=0)
    total_likes = models.IntegerField(default=0)
    total_shares = models.IntegerField(default=0)
    total_comments = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'platform', 'date']
        indexes = [
            models.Index(fields=['user', 'platform', 'date']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.platform.display_name} - {self.date}"
    
    @property
    def success_rate(self):
        if self.total_posts == 0:
            return 0.0
        return (self.successful_posts / self.total_posts) * 100
    
    @property
    def engagement_rate(self):
        if self.total_reach == 0:
            return 0.0
        return (self.total_engagement / self.total_reach) * 100

class ContentPerformance(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='content_performance')
    content_type = models.CharField(max_length=20)  # image, video, text
    platform = models.ForeignKey(SocialPlatform, on_delete=models.CASCADE)
    avg_engagement_rate = models.FloatField(default=0.0)
    avg_reach = models.IntegerField(default=0)
    best_posting_time = models.TimeField(null=True, blank=True)
    total_posts_analyzed = models.IntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'content_type', 'platform']
        indexes = [
            models.Index(fields=['user', 'platform', 'content_type']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.content_type} on {self.platform.display_name}"

class HashtagAnalytics(models.Model):
    hashtag = models.CharField(max_length=200)
    platform = models.ForeignKey(SocialPlatform, on_delete=models.CASCADE)
    usage_count = models.IntegerField(default=0)
    total_engagement = models.IntegerField(default=0)
    avg_engagement_per_post = models.FloatField(default=0.0)
    trending_score = models.FloatField(default=0.0)
    last_used = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['hashtag', 'platform']
        indexes = [
            models.Index(fields=['platform', 'trending_score']),
        ]
    
    def __str__(self):
        return f"#{self.hashtag} on {self.platform.display_name}"

class UserGrowthMetrics(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='growth_metrics')
    platform = models.ForeignKey(SocialPlatform, on_delete=models.CASCADE)
    date = models.DateField()
    followers_count = models.IntegerField(default=0)
    following_count = models.IntegerField(default=0)
    posts_count = models.IntegerField(default=0)
    engagement_rate = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'platform', 'date']
        indexes = [
            models.Index(fields=['user', 'platform', 'date']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.platform.display_name} - {self.date}"
