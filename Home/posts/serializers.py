from rest_framework import serializers
from .models import Post, PlatformPost, PostAnalytics

class PostSerializer(serializers.ModelSerializer):
    platform_posts = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = ['id', 'master_content', 'media_file', 'media_type', 'status', 'created_at', 'updated_at', 'posted_at', 'platform_posts']
    
    def get_platform_posts(self, obj):
        return PlatformPostSerializer(obj.platform_posts.all(), many=True).data

class PlatformPostSerializer(serializers.ModelSerializer):
    platform = serializers.StringRelatedField()
    analytics = serializers.SerializerMethodField()
    
    class Meta:
        model = PlatformPost
        fields = ['id', 'platform', 'content', 'hashtags', 'status', 'engagement_likes', 'engagement_shares', 
                  'engagement_comments', 'engagement_reach', 'posted_at', 'analytics']
    
    def get_analytics(self, obj):
        try:
            return PostAnalyticsSerializer(obj.analytics).data
        except PostAnalytics.DoesNotExist:
            return None

class PostAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostAnalytics
        fields = ['views', 'clicks', 'shares', 'likes', 'comments', 'saves', 'engagement_rate', 'reach', 'impressions']

class CreatePostSerializer(serializers.ModelSerializer):
    platforms = serializers.ListField(child=serializers.CharField())
    
    class Meta:
        model = Post
        fields = ['master_content', 'media_file', 'media_type', 'platforms']
    
    def create(self, validated_data):
        platforms = validated_data.pop('platforms')
        post = Post.objects.create(**validated_data)
        
        # Create platform posts for each selected platform
        for platform_name in platforms:
            try:
                platform = SocialPlatform.objects.get(name=platform_name)
                PlatformPost.objects.create(
                    post=post,
                    platform=platform,
                    content=validated_data['master_content']
                )
            except SocialPlatform.DoesNotExist:
                continue
        
        return post

class SchedulePostSerializer(serializers.Serializer):
    post_id = serializers.UUIDField()
    platforms = serializers.ListField(child=serializers.CharField())
    scheduled_time = serializers.DateTimeField()
    frequency = serializers.ChoiceField(choices=[
        ('once', 'Once'),
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
    ])
