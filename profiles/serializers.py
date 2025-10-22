from rest_framework import serializers
from .models import UserProfile
class UserProfileListSerializer(serializers.ModelSerializer):
    username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = UserProfile
        fields = ['username', 'company_name', 'profile_picture']


class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = UserProfile
        fields = [
            'id', 'username', 'company_name', 'company_service',
            'designation', 'email', 'phone', 'place',
            'profile_picture', 'created_at'
        ]
        read_only_fields = ['username', 'created_at']
