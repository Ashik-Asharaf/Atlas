from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Post, PlatformPost
from .serializers import PostSerializer, CreatePostSerializer, SchedulePostSerializer
from core.models import SocialPlatform

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def post_list(request):
    posts = Post.objects.filter(user=request.user).order_by('-created_at')
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def create_post(request):
    serializer = CreatePostSerializer(data=request.data)
    if serializer.is_valid():
        post = serializer.save(user=request.user)
        return Response(PostSerializer(post).data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)
    serializer = PostSerializer(post)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def generate_ai_content(request):
    original_content = request.data.get('content')
    platform_name = request.data.get('platform')
    content_type = request.data.get('content_type', 'caption')
    
    try:
        platform = SocialPlatform.objects.get(name=platform_name)
    except SocialPlatform.DoesNotExist:
        return Response(
            {'error': 'Platform not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Generate AI content based on platform and content type
    ai_content = generate_content_for_platform(original_content, platform_name, content_type)
    
    # Save AI content to database
    from core.models import AIContent, UserProfile
    AIContent.objects.create(
        original_content=original_content,
        content_type=content_type,
        platform=platform,
        generated_content=ai_content['content'],
        tokens_used=ai_content['tokens_used']
    )
    
    # Deduct AI credits
    profile = UserProfile.objects.get(user=request.user)
    profile.ai_credits -= ai_content['tokens_used']
    profile.save()
    
    return Response({
        'content': ai_content['content'],
        'tokens_used': ai_content['tokens_used'],
        'remaining_credits': profile.ai_credits
    })

def generate_content_for_platform(content, platform, content_type):
    """Generate AI content based on platform and content type"""
    prompts = {
        'instagram': {
            'caption': f"Create an engaging Instagram caption for: {content}. Include relevant hashtags.",
            'hashtags': f"Generate 10 relevant hashtags for: {content}"
        },
        'linkedin': {
            'caption': f"Write a professional LinkedIn post for: {content}. Keep it business-focused.",
            'hashtags': f"Generate 5 professional hashtags for: {content}"
        },
        'twitter': {
            'caption': f"Create a concise Twitter post (under 280 chars) for: {content}. Include hashtags.",
            'hashtags': f"Generate 5 trending hashtags for: {content}"
        },
        'pinterest': {
            'caption': f"Write a Pinterest description for: {content}. Focus on visual appeal.",
            'hashtags': f"Generate 8 Pinterest-friendly hashtags for: {content}"
        }
    }
    
    # Mock AI response (replace with actual OpenAI API call)
    mock_responses = {
        'instagram': {
            'caption': f"🚀 {content} #innovation #tech #business #growth #success",
            'hashtags': "#innovation #tech #business #growth #success #startup #entrepreneur"
        },
        'linkedin': {
            'caption': f"Excited to share insights on {content}. This represents our commitment to excellence and innovation in the industry. #business #leadership #professional",
            'hashtags': "#business #leadership #professional #innovation #industry"
        },
        'twitter': {
            'caption': f"Big news! {content}. Innovation meets excellence. #tech #business #growth",
            'hashtags': "#tech #business #growth #innovation #startup"
        },
        'pinterest': {
            'caption': f"Discover the latest trends in {content}. Perfect for professionals looking to grow their impact.",
            'hashtags': "#trends #professional #growth #innovation #inspiration"
        }
    }
    
    response = mock_responses.get(platform, mock_responses['instagram'])
    return {
        'content': response[content_type],
        'tokens_used': 50  # Mock token usage
    }

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def schedule_post(request):
    serializer = SchedulePostSerializer(data=request.data)
    if serializer.is_valid():
        # Create scheduled post logic here
        return Response({'success': True, 'message': 'Post scheduled successfully'})
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def post_now(request):
    post_id = request.data.get('post_id')
    post = get_object_or_404(Post, id=post_id, user=request.user)
    
    # Post to all connected platforms
    platform_posts = post.platform_posts.filter(status='pending')
    posted_count = 0
    failed_count = 0
    
    for platform_post in platform_posts:
        try:
            # Mock posting logic (replace with actual API calls)
            platform_post.status = 'posted'
            platform_post.posted_at = timezone.now()
            platform_post.save()
            posted_count += 1
        except Exception as e:
            platform_post.status = 'failed'
            platform_post.error_message = str(e)
            platform_post.save()
            failed_count += 1
    
    return Response({
        'success': True,
        'posted_count': posted_count,
        'failed_count': failed_count,
        'message': f'Posted to {posted_count} platforms, {failed_count} failed'
    })
