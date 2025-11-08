from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from conversations.views import ConversationViewSet, QueryViewSet

router = DefaultRouter()
router.register(r'conversations', ConversationViewSet)
router.register(r'query', QueryViewSet, basename='query')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]