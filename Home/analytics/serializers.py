from rest_framework import serializers
from .models import PlatformAnalytics, ContentPerformance, HashtagAnalytics, UserGrowthMetrics
from core.models import SocialPlatform

class PlatformAnalyticsSerializer(serializers.ModelSerializer):
    platform = serializers.StringRelatedField()
    
    class Meta:
        model = PlatformAnalytics
        fields = ['id', 'platform', 'date', 'total_posts', 'successful_posts', 'failed_posts', 
                  'total_reach', 'total_engagement', 'success_rate', 'engagement_rate']

class ContentPerformanceSerializer(serializers.ModelSerializer):
    platform = serializers.StringRelatedField()
    
    class Meta:
        model = ContentPerformance
        fields = ['id', 'content_type', 'platform', 'avg_engagement_rate', 'avg_reach', 
                  'best_posting_time', 'total_posts_analyzed']

class HashtagAnalyticsSerializer(serializers.ModelSerializer):
    platform = serializers.StringRelatedField()
    
    class Meta:
        model = HashtagAnalytics
        fields = ['id', 'hashtag', 'platform', 'usage_count', 'total_engagement', 
                  'avg_engagement_per_post', 'trending_score']

class UserGrowthMetricsSerializer(serializers.ModelSerializer):
    platform = serializers.StringRelatedField()
    
    class Meta:
        model = UserGrowthMetrics
        fields = ['id', 'platform', 'date', 'followers_count', 'following_count', 
                  'posts_count', 'engagement_rate']

class AnalyticsOverviewSerializer(serializers.Serializer):
    total_posts = serializers.IntegerField()
    total_reach = serializers.IntegerField()
    total_engagement = serializers.IntegerField()
    success_rate = serializers.FloatField()
    platform_breakdown = serializers.DictField()
    growth_rate = serializers.FloatField()
