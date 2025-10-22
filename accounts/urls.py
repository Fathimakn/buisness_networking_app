from django.urls import path
from .views import RegisterView, LoginView,ForgotPasswordView,ResetPasswordView,LogoutView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('reset-password/<int:uid>/<str:token>/', ResetPasswordView.as_view(), name='reset-password'),
    path('logout/', LogoutView.as_view(), name='logout'),
     # 🔑 JWT endpoints
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),   # Get access + refresh
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),  # Get new access using refresh
]
#need to test forgot password and reset password using jwt..