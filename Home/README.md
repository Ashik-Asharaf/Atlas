# Social Media Manager - Django Backend

A comprehensive Django backend for multi-platform social media management.

## Features

### 🚀 Multi-Platform Support
- Instagram integration
- LinkedIn professional networking
- X (Twitter) real-time posting
- Pinterest visual content sharing

### 🤖 AI-Powered Content Generation
- Smart caption generation
- Hashtag optimization
- Platform-specific content adaptation
- Token-based credit system

### 📅 Smart Scheduling
- Optimal posting time analysis
- Recurring post scheduling
- Multi-platform coordination
- Timezone support

### 📊 Analytics & Insights
- Performance tracking
- Engagement metrics
- Growth analytics
- Content performance analysis

## API Endpoints

### Authentication
- `POST /api/auth/login/` - User login
- `POST /api/auth/register/` - User registration
- `GET /api/auth/profile/` - User profile
- `GET /api/auth/platforms/` - Available platforms
- `GET /api/auth/accounts/` - Connected accounts

### Posts Management
- `GET /api/posts/` - List posts
- `POST /api/posts/create/` - Create post
- `GET /api/posts/<id>/` - Post details
- `POST /api/posts/generate-ai/` - Generate AI content
- `POST /api/posts/schedule/` - Schedule post
- `POST /api/posts/post-now/` - Post immediately

### Scheduling
- `GET /api/scheduling/list/` - Scheduled posts
- `POST /api/scheduling/schedule/` - Create schedule
- `GET /api/scheduling/optimal-times/` - Optimal posting times
- `GET /api/scheduling/campaigns/` - Promotion campaigns

### Analytics
- `GET /api/analytics/overview/` - Analytics overview
- `GET /api/analytics/platform/` - Platform analytics
- `GET /api/analytics/content/` - Content performance
- `GET /api/analytics/hashtags/` - Hashtag analytics
- `GET /api/analytics/growth/` - User growth metrics

## Setup Instructions

### 1. Install Dependencies
```bash
pip install django djangorestframework django-cors-headers python-decouple
```

### 2. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser
```bash
python manage.py createsuperuser
```

### 4. Start Development Server
```bash
python manage.py runserver 0.0.0.0:8000
```

### 5. Access Admin Panel
Visit `http://localhost:8000/admin/`

## Database Models

### Core Models
- **User**: Extended Django user model
- **SocialPlatform**: Platform configurations
- **SocialAccount**: Connected social accounts
- **AIContent**: Generated AI content history
- **UserProfile**: User preferences and credits

### Posts Models
- **Post**: Master post content
- **PlatformPost**: Platform-specific posts
- **PostAnalytics**: Engagement metrics

### Scheduling Models
- **ScheduledPost**: Post scheduling
- **OptimalPostingTime**: Best posting times
- **PromotionCampaign**: Marketing campaigns

### Analytics Models
- **PlatformAnalytics**: Platform performance
- **ContentPerformance**: Content type analysis
- **HashtagAnalytics**: Hashtag performance
- **UserGrowthMetrics**: Growth tracking

## Frontend Integration

The backend provides RESTful APIs that integrate with your HTML templates:

- **Dashboard**: Real-time analytics and post management
- **Create Post**: Multi-platform content creation
- **Schedule**: Advanced scheduling interface
- **Analytics**: Comprehensive performance dashboard
- **Connections**: Social account management

## Security Features

- Token-based authentication
- CORS configuration
- Input validation
- SQL injection protection
- XSS protection

## Development

The backend is structured with Django best practices:
- Modular app architecture
- RESTful API design
- Comprehensive error handling
- Logging and monitoring
- Scalable database design

## Next Steps

1. Connect real social media APIs
2. Implement AI content generation
3. Add real-time notifications
4. Set up background task processing
5. Deploy to production environment
