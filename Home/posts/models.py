from django.db import models
from django.contrib.auth.models import User
from core.models import SocialPlatform
import uuid
import os

def get_media_upload_path(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    return os.path.join('posts', filename)

class Post(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('scheduled', 'Scheduled'),
        ('posted', 'Posted'),
        ('failed', 'Failed'),
    ]
    
    MEDIA_TYPE_CHOICES = [
        ('image', 'Image'),
        ('video', 'Video'),
        ('text', 'Text'),
        ('carousel', 'Carousel'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    master_content = models.TextField()
    media_file = models.FileField(upload_to=get_media_upload_path, blank=True, null=True)
    media_type = models.CharField(max_length=20, choices=MEDIA_TYPE_CHOICES, default='text')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    posted_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.id}"

class PlatformPost(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('posted', 'Posted'),
        ('failed', 'Failed'),
    ]
    
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='platform_posts')
    platform = models.ForeignKey(SocialPlatform, on_delete=models.CASCADE)
    platform_post_id = models.CharField(max_length=200, blank=True)
    content = models.TextField()
    hashtags = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    error_message = models.TextField(blank=True)
    engagement_likes = models.IntegerField(default=0)
    engagement_shares = models.IntegerField(default=0)
    engagement_comments = models.IntegerField(default=0)
    engagement_reach = models.IntegerField(default=0)
    posted_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['post', 'platform']
    
    def __str__(self):
        return f"{self.post.id} - {self.platform.display_name}"

class PostAnalytics(models.Model):
    platform_post = models.OneToOneField(PlatformPost, on_delete=models.CASCADE, related_name='analytics')
    views = models.IntegerField(default=0)
    clicks = models.IntegerField(default=0)
    shares = models.IntegerField(default=0)
    likes = models.IntegerField(default=0)
    comments = models.IntegerField(default=0)
    saves = models.IntegerField(default=0)
    engagement_rate = models.FloatField(default=0.0)
    reach = models.IntegerField(default=0)
    impressions = models.IntegerField(default=0)
    collected_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Analytics for {self.platform_post.platform.display_name} - {self.platform_post.post.id}"
