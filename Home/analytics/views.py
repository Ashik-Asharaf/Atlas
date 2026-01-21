from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Sum, Avg, Count
from django.utils import timezone
from datetime import timedelta
from .models import PlatformAnalytics, ContentPerformance, HashtagAnalytics, UserGrowthMetrics
from .serializers import AnalyticsOverviewSerializer

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def analytics_overview(request):
    # Mock analytics data
    overview = {
        'total_posts': 24,
        'total_reach': 15200,
        'total_engagement': 847,
        'success_rate': 92.5,
        'platform_breakdown': {
            'Instagram': {'posts': 8, 'reach': 8000, 'engagement': 450},
            'LinkedIn': {'posts': 6, 'reach': 5000, 'engagement': 280},
            'Twitter': {'posts': 6, 'reach': 2200, 'engagement': 117},
        },
        'growth_rate': 15.3
    }
    serializer = AnalyticsOverviewSerializer(overview)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def platform_analytics(request):
    # Mock platform analytics
    analytics = [
        {
            'platform': 'Instagram',
            'date': '2025-01-20',
            'total_posts': 8,
            'successful_posts': 8,
            'failed_posts': 0,
            'total_reach': 8000,
            'total_engagement': 450,
            'success_rate': 100.0,
            'engagement_rate': 5.6
        },
        {
            'platform': 'LinkedIn',
            'date': '2025-01-20',
            'total_posts': 6,
            'successful_posts': 5,
            'failed_posts': 1,
            'total_reach': 5000,
            'total_engagement': 280,
            'success_rate': 83.3,
            'engagement_rate': 5.6
        }
    ]
    return Response(analytics)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def content_performance(request):
    # Mock content performance data
    performance = [
        {
            'content_type': 'image',
            'platform': 'Instagram',
            'avg_engagement_rate': 6.2,
            'avg_reach': 1200,
            'best_posting_time': '18:30:00',
            'total_posts_analyzed': 15
        },
        {
            'content_type': 'video',
            'platform': 'Instagram',
            'avg_engagement_rate': 8.5,
            'avg_reach': 2500,
            'best_posting_time': '19:00:00',
            'total_posts_analyzed': 8
        }
    ]
    return Response(performance)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def hashtag_analytics(request):
    # Mock hashtag analytics
    hashtags = [
        {
            'hashtag': 'innovation',
            'platform': 'Twitter',
            'usage_count': 45,
            'total_engagement': 1200,
            'avg_engagement_per_post': 26.7,
            'trending_score': 85.2
        },
        {
            'hashtag': 'technology',
            'platform': 'LinkedIn',
            'usage_count': 32,
            'total_engagement': 890,
            'avg_engagement_per_post': 27.8,
            'trending_score': 78.5
        }
    ]
    return Response(hashtags)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def user_growth(request):
    # Mock user growth metrics
    growth = [
        {
            'platform': 'Instagram',
            'date': '2025-01-20',
            'followers_count': 1250,
            'following_count': 340,
            'posts_count': 45,
            'engagement_rate': 4.8
        },
        {
            'platform': 'LinkedIn',
            'date': '2025-01-20',
            'followers_count': 890,
            'following_count': 220,
            'posts_count': 32,
            'engagement_rate': 6.2
        }
    ]
    return Response(growth)
