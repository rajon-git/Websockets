from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('auth/register/', CreateUserView.as_view(), name="register"),
    path('users/', UserListView.as_view(), name="user-list"),
    path('auth/token/', TokenObtainPairView.as_view(), name="login"),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name="auth-refresh-token"),
    path('conversations/', ConversationLisetCreateView.as_view(), name="conversation-list-create"),
    path('conversations/<int:conversation_id>/messages/', MessageLisetCreateView.as_view(), name="messaage-list-create"),
    path('conversations/<int:conversation_id>/messages/<int:pk>/', MessageLisetCreateView.as_view(), name="messaage-detail-destroy"),
]