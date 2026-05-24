"""Root URL Configuration."""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView
from apps.analytics import chatbot_views, news_views, selector_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/dashboard/', permanent=False)),
    path('accounts/',    include('apps.accounts.urls')),
    path('dashboard/',   include('apps.analytics.urls')),
    path('predictions/', include('apps.predictions.urls')),
    path('jobs/',        include('apps.jobs.urls')),
    path('chatbot/',     chatbot_views.chatbot_page, name='chatbot'),
    path('chatbot/api/', chatbot_views.chatbot_api,  name='chatbot-api'),
    path('news/',        news_views.news_page,       name='news'),
    path('news/api/',    news_views.news_api,        name='news-api'),
    path('explore/',     selector_views.selector_page, name='explore'),
    path('api/v1/auth/',        include('apps.accounts.urls_api')),
    path('api/v1/predictions/', include('apps.predictions.urls_api')),
    path('api/v1/jobs/',        include('apps.jobs.urls_api')),
    path('api/v1/analytics/',   include('apps.analytics.urls_api')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

admin.site.site_header = "Admission & Job Prediction System"
admin.site.site_title  = "AJPS Admin"
admin.site.index_title = "System Administration"