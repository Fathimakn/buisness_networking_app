from django.urls import path
from .views import UserProfileCreateView, UserProfileDetailView,UserSearchView,PublicUserProfileDetailView, UserProfileListView

urlpatterns = [
    path('user_profile_register/', UserProfileCreateView.as_view(), name='profile-register'),
    path('user_profile_view_edit/', UserProfileDetailView.as_view(), name='profile-detail'),
    path('search-users/', UserSearchView.as_view(), name='search-users'),
    path('user_profile/<str:username>/', PublicUserProfileDetailView.as_view(), name='public-profile-detail'),
    path('all-users/', UserProfileListView.as_view(), name='all-users'),
]
