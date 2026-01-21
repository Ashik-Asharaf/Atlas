from rest_framework import serializers
from django.contrib.auth.models import User
from .models import SocialPlatform, SocialAccount, UserProfile, AIContent

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class SocialPlatformSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialPlatform
        fields = ['id', 'name', 'display_name', 'is_active']

class SocialAccountSerializer(serializers.ModelSerializer):
    platform = SocialPlatformSerializer(read_only=True)
    
    class Meta:
        model = SocialAccount
        fields = ['id', 'platform', 'username', 'is_connected', 'created_at']

class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    social_accounts = SocialAccountSerializer(source='user.social_accounts', many=True, read_only=True)
    
    class Meta:
        model = UserProfile
        fields = ['user', 'ai_credits', 'timezone', 'auto_hashtag_generation', 'auto_optimal_timing', 'social_accounts']

class AIContentSerializer(serializers.ModelSerializer):
    platform = SocialPlatformSerializer(read_only=True)
    
    class Meta:
        model = AIContent
        fields = ['id', 'original_content', 'content_type', 'platform', 'generated_content', 'tokens_used', 'created_at']

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password_confirm = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm', 'first_name', 'last_name']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("Passwords don't match")
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        UserProfile.objects.create(user=user)
        return user
