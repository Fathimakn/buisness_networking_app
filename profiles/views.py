
from rest_framework import generics, permissions, filters
from .models import UserProfile
from .serializers import UserProfileSerializer,UserProfileListSerializer
from rest_framework.permissions import AllowAny

from rest_framework import generics
from django.db.models import Q

# Create a profile
class UserProfileCreateView(generics.CreateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
from django.db.models import Q


# Retrieve or update own profile
class UserProfileDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return UserProfile.objects.get(user=self.request.user)
# for seraching users by username, company_name, company_service

class UserSearchView(generics.ListAPIView):
    serializer_class = UserProfileListSerializer  # <-- basic info
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        username = self.request.query_params.get('username')
        company_name = self.request.query_params.get('company_name')
        company_service = self.request.query_params.get('company_service')

        if not any([username, company_name, company_service]):
            return UserProfile.objects.none()

        q = Q()
        if username:
            q |= Q(user__username__icontains=username)
        if company_name:
            q |= Q(company_name__icontains=company_name)
        if company_service:
            q |= Q(company_service__icontains=company_service)

        return UserProfile.objects.filter(q)

# to list all users' profiles publicly basic info only

class UserProfileListView(generics.ListAPIView):
    queryset = UserProfile.objects.select_related('user').all()
    serializer_class = UserProfileListSerializer
    permission_classes = [permissions.IsAuthenticated]  # public endpoint
# to view public profile in deatil by username
from rest_framework import generics, permissions
from .models import UserProfile
from .serializers import UserProfileSerializer
from django.shortcuts import get_object_or_404

class PublicUserProfileDetailView(generics.RetrieveAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        username = self.kwargs['username']  # from URL
        return get_object_or_404(UserProfile, user__username=username)


# need to test the list and public detail view along with convret alllow any classees to authenticated
# need to add username in the user profile table