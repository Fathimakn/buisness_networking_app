# from rest_framework import generics, status, permissions
# from rest_framework.response import Response
# from django.contrib.auth.models import User
# from django.contrib.auth import authenticate
# from rest_framework.authtoken.models import Token
# from .serializers import RegisterSerializer, LoginSerializer, ForgotPasswordSerializer, ResetPasswordSerializer
# from django.contrib.auth.tokens import default_token_generator
# from django.conf import settings
# from django.contrib.auth import get_user_model
# from django.contrib.auth.tokens import PasswordResetTokenGenerator
# from django.core.mail import send_mail
# from django.utils.encoding import force_bytes, force_str
# from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
# from rest_framework.views import APIView
# from rest_framework.permissions import AllowAny
# # ---------------------------
# # Register API
# # ---------------------------
# class RegisterView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     serializer_class = RegisterSerializer
#     permission_classes = [permissions.AllowAny]

#     def create(self, request, *args, **kwargs):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         user = serializer.save()
#         # token, created = Token.objects.get_or_create(user=user)

#         return Response({
#             "message": "Registration successful",
#             "user": {
#                 "id": user.id,
#                 "username": user.username,
#                 "email": user.email
#             },
#             # "token": token.key
#         }, status=status.HTTP_201_CREATED)

# # ---------------------------
# # Login API
# # ---------------------------
# class LoginView(generics.GenericAPIView):
#     serializer_class = LoginSerializer
#     permission_classes = [permissions.AllowAny]

#     def post(self, request, *args, **kwargs):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)

#         user = authenticate(
#             username=serializer.validated_data['username'],
#             password=serializer.validated_data['password']
#         )

#         if user:
#             # token, created = Token.objects.get_or_create(user=user)
#             return Response({
#                 "message": "Login successful",
#                 "user": {
#                     "id": user.id,
#                     "username": user.username,
#                     "email": user.email
#                 },
#                 # "token": token.key
#             }, status=status.HTTP_200_OK)
#         else:
#             return Response({
#                 "message": "Invalid credentials"
#             }, status=status.HTTP_401_UNAUTHORIZED)
# # ---------------------------
# # Forgot Password API


# from rest_framework import generics, status, permissions
# from rest_framework.response import Response
# from django.contrib.auth.models import User
# from django.core.mail import send_mail
# from .models import PasswordResetToken
# from .serializers import ResetPasswordSerializer
# class ForgotPasswordView(generics.GenericAPIView):
#     permission_classes = [permissions.AllowAny]

#     def post(self, request):
#         email = request.data.get("email")
#         if not email:
#             return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)

#         try:
#             user = User.objects.get(email=email)
#         except User.DoesNotExist:
#             return Response({"error": "User with this email does not exist"}, status=status.HTTP_404_NOT_FOUND)

#         reset_token = PasswordResetToken.objects.create(user=user)

#         # Send email (example)
#         reset_link = reset_url = f"http://127.0.0.1:8000/api/accounts/reset-password/{user.id}/{reset_token.token}/"
#         send_mail(
#             subject="Reset your password",
#             message=f"Click the link to reset your password: {reset_link}",
#             from_email="support@myapp.com",
#             recipient_list=[user.email],
#         )

#         return Response({"message": "Password reset link sent"}, status=status.HTTP_200_OK)

# # ---------------------------
# # Reset Password API
# # ---------------------------

# from .serializers import ResetPasswordSerializer

# class ResetPasswordView(generics.GenericAPIView):
#     permission_classes = [AllowAny]
#     serializer_class = ResetPasswordSerializer  

#     def post(self, request, uid, token):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)

#         # Here you would fetch the user and reset password logic
#         try:
#             user = User.objects.get(id=uid)
#         except User.DoesNotExist:
#             return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

#         # Assuming token is valid (you need to implement token validation)
#         user.set_password(serializer.validated_data['new_password'])
#         user.save()

#         return Response({"message": "Password reset successfully"}, status=status.HTTP_200_OK)
from rest_framework import generics, status, permissions
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.permissions import AllowAny
from django.core.mail import send_mail
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

from .serializers import RegisterSerializer, LoginSerializer, ResetPasswordSerializer
from .models import PasswordResetToken

# JWT imports
from rest_framework_simplejwt.tokens import RefreshToken

# ---------------------------
# Register API
# ---------------------------
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return Response({
            "message": "Registration successful",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email
            }
        }, status=status.HTTP_201_CREATED)


# ---------------------------
# Login API
# ---------------------------
class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = authenticate(
            username=serializer.validated_data['username'],
            password=serializer.validated_data['password']
        )

        if user:
            # Generate JWT tokens
            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)

            return Response({
                "message": "Login successful",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email
                },
                "tokens": {
                    "refresh": str(refresh),
                    "access": access_token
                }
            }, status=status.HTTP_200_OK)
        else:
            return Response({"message": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

# ---------------------------
# Logout API    
# ---------------------------
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()  # mark the token as invalid
            return Response({"message": "Logout successful"}, status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response({"error": "Invalid or missing token"}, status=status.HTTP_400_BAD_REQUEST)

# ---------------------------
# Forgot Password API
# ---------------------------
class ForgotPasswordView(generics.GenericAPIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get("email")
        if not email:
            return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "User with this email does not exist"}, status=status.HTTP_404_NOT_FOUND)

        reset_token = PasswordResetToken.objects.create(user=user)

        reset_link = f"http://127.0.0.1:8000/api/accounts/reset-password/{user.id}/{reset_token.token}/"
        send_mail(
            subject="Reset your password",
            message=f"Click the link to reset your password: {reset_link}",
            from_email="support@myapp.com",
            recipient_list=[user.email],
        )

        return Response({"message": "Password reset link sent"}, status=status.HTTP_200_OK)


# ---------------------------
# Reset Password API
# ---------------------------
class ResetPasswordView(generics.GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = ResetPasswordSerializer  

    def post(self, request, uid, token):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            user = User.objects.get(id=uid)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

        # Validate token if you implemented
        user.set_password(serializer.validated_data['new_password'])
        user.save()

        return Response({"message": "Password reset successfully"}, status=status.HTTP_200_OK)
