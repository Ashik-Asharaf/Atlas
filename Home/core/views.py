from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .serializers import UserSerializer, UserProfileSerializer, LoginSerializer, RegisterSerializer
from .models import UserProfile, SocialAccount, SocialPlatform

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        user = authenticate(username=username, password=password)
        
        if user:
            token, created = Token.objects.get_or_create(user=user)
            user_serializer = UserSerializer(user)
            profile_serializer = UserProfileSerializer(user.profile)
            
            return Response({
                'token': token.key,
                'user': user_serializer.data,
                'profile': profile_serializer.data
            })
        else:
            return Response(
                {'error': 'Invalid credentials'}, 
                status=status.HTTP_401_UNAUTHORIZED
            )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        user_serializer = UserSerializer(user)
        profile_serializer = UserProfileSerializer(user.profile)
        
        return Response({
            'token': token.key,
            'user': user_serializer.data,
            'profile': profile_serializer.data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def profile(request):
    profile_serializer = UserProfileSerializer(request.user.profile)
    return Response(profile_serializer.data)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def social_platforms(request):
    platforms = SocialPlatform.objects.filter(is_active=True)
    serializer = SocialPlatformSerializer(platforms, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def connected_accounts(request):
    accounts = SocialAccount.objects.filter(user=request.user)
    serializer = SocialAccountSerializer(accounts, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def connect_social_account(request):
    platform_id = request.data.get('platform_id')
    account_data = request.data.get('account_data', {})
    
    try:
        platform = SocialPlatform.objects.get(id=platform_id)
        account, created = SocialAccount.objects.update_or_create(
            user=request.user,
            platform=platform,
            defaults={
                'account_id': account_data.get('account_id'),
                'username': account_data.get('username'),
                'access_token': account_data.get('access_token'),
                'refresh_token': account_data.get('refresh_token'),
                'is_connected': True
            }
        )
        
        return Response({
            'success': True,
            'account': SocialAccountSerializer(account).data
        })
    except SocialPlatform.DoesNotExist:
        return Response(
            {'error': 'Platform not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def disconnect_social_account(request):
    platform_id = request.data.get('platform_id')
    
    try:
        platform = SocialPlatform.objects.get(id=platform_id)
        account = SocialAccount.objects.get(user=request.user, platform=platform)
        account.delete()
        return Response({'success': True})
    except (SocialPlatform.DoesNotExist, SocialAccount.DoesNotExist):
        return Response(
            {'error': 'Account not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
