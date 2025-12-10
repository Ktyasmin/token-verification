from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        extra_kwargs = {
            'password': {'write_only': True}  # don't show password in GET
        }

    def create(self, validated_data):
        # Use the custom User model's create_user method or handle hashing here
        user = User.objects.create_user(**validated_data)
        return user
