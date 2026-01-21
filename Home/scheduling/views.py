from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import ScheduledPost, OptimalPostingTime, PromotionCampaign
from .serializers import CreateScheduleSerializer, ScheduledPostSerializer
from django.utils import timezone

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def schedule_list(request):
    schedules = ScheduledPost.objects.filter(user=request.user).order_by('scheduled_time')
    serializer = ScheduledPostSerializer(schedules, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def create_schedule(request):
    serializer = CreateScheduleSerializer(data=request.data)
    if serializer.is_valid():
        # Create scheduled post logic here
        return Response({'success': True, 'message': 'Post scheduled successfully'})
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def optimal_times(request):
    # Mock optimal posting times
    optimal_times = [
        {'platform': 'Instagram', 'day': 'Monday', 'time': '9:00 AM', 'engagement_score': 85},
        {'platform': 'Instagram', 'day': 'Tuesday', 'time': '2:00 PM', 'engagement_score': 78},
        {'platform': 'LinkedIn', 'day': 'Wednesday', 'time': '10:00 AM', 'engagement_score': 92},
        {'platform': 'LinkedIn', 'day': 'Thursday', 'time': '1:00 PM', 'engagement_score': 88},
        {'platform': 'Twitter', 'day': 'Friday', 'time': '12:00 PM', 'engagement_score': 75},
        {'platform': 'Twitter', 'day': 'Saturday', 'time': '3:00 PM', 'engagement_score': 82},
    ]
    return Response(optimal_times)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def promotion_campaigns(request):
    campaigns = PromotionCampaign.objects.filter(user=request.user).order_by('-created_at')
    serializer = PromotionCampaignSerializer(campaigns, many=True)
    return Response(serializer.data)
