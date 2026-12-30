from django.urls import path
from .views import RegisterView, UserProfileView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView, TokenBlacklistView


urlpatterns = [
    path('register/', RegisterView.as_view(), name="register"),
    path('login/', TokenObtainPairView.as_view(), name="login"),
    path('token/refresh/', TokenRefreshView.as_view(), name="token_refresh"), 
    path('token/verify/', TokenVerifyView.as_view(), name="token_verify"),
    path('logout/', TokenBlacklistView.as_view(), name="logout"),
    path('profile/', UserProfileView.as_view(), name="profile"),
]