from rest_framework import serializers
from .models import ScheduledPost, OptimalPostingTime, PromotionCampaign
from core.models import SocialPlatform

class ScheduledPostSerializer(serializers.ModelSerializer):
    platforms = serializers.StringRelatedField(many=True)
    post = serializers.StringRelatedField()
    
    class Meta:
        model = ScheduledPost
        fields = ['id', 'post', 'platforms', 'scheduled_time', 'timezone', 'frequency', 'is_active', 'is_processed']

class OptimalPostingTimeSerializer(serializers.ModelSerializer):
    platform = serializers.StringRelatedField()
    get_day_display = serializers.CharField(read_only=True)
    
    class Meta:
        model = OptimalPostingTime
        fields = ['id', 'platform', 'day_of_week', 'hour', 'engagement_score', 'get_day_display']

class PromotionCampaignSerializer(serializers.ModelSerializer):
    platforms = serializers.StringRelatedField(many=True)
    posts = serializers.StringRelatedField(many=True)
    
    class Meta:
        model = PromotionCampaign
        fields = ['id', 'name', 'description', 'platforms', 'posts', 'status', 'budget', 'spent', 
                  'start_date', 'end_date', 'target_audience', 'created_at']

class CreateScheduleSerializer(serializers.Serializer):
    post_id = serializers.UUIDField()
    platforms = serializers.ListField(child=serializers.CharField())
    scheduled_time = serializers.DateTimeField()
    frequency = serializers.ChoiceField(choices=[
        ('once', 'Once'),
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
    ])
    timezone = serializers.CharField(max_length=50, default='UTC')
