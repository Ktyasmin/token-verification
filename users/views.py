# from django.shortcuts import render

# # Create your views here.
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from .models import User
# from .serializers import UserSerializer

# @api_view(['POST'])
# def add_user(request):
#     serializer = UserSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response({"message": "User added successfully!"})
#     return Response(serializer.errors)

# @api_view(['GET'])
# def get_users(request):
#     users = User.objects.all()
#     serializer = UserSerializer(users, many=True)
#     return Response(serializer.data)



# import json
# import secrets
# from rest_framework.decorators import api_view, authentication_classes
# from rest_framework.response import Response
# from rest_framework.exceptions import AuthenticationFailed
# from .auth import TokenAuthentication
# from .token_store import active_token
# from .models import User
# from .serializers import UserSerializer


# # ------------ LOGIN (same as your Node.js /auth) -------------
# @api_view(['POST'])
# def auth_login(request):
#     global active_token

#     username = request.data.get("username")
#     password = request.data.get("password")

#     if username == "yas" and password == "123456":
#         active_token = secrets.token_hex(24)
#         return Response({
#             "message": "Login successful",
#             "token": active_token,
#             "token_type": "Bearer"
#         })

#     return Response({"message": "Invalid credentials"}, status=401)


# # ------------ ADD USER (unprotected or protected as you choose) -------------
# @api_view(['POST'])
# @authentication_classes([TokenAuthentication])      # <---- PROTECTED
# def add_user(request):
#     serializer = UserSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response({"message": "User added successfully!"})
#     return Response(serializer.errors)


# # ------------ GET USERS (protected route like Node.js) -------------
# @api_view(['GET'])
# @authentication_classes([TokenAuthentication])      # <---- PROTECTED
# def get_users(request):
#     users = User.objects.all()
#     serializer = UserSerializer(users, many=True)
#     return Response(serializer.data)




import secrets
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .auth import TokenAuthentication
from .token_store import active_token
from .models import User
from .serializers import UserSerializer

# Fixed credentials
FIXED_USERNAME = "yas"
FIXED_PASSWORD = "123456"

# ---------------- LOGIN ----------------
@api_view(['POST'])
@permission_classes([AllowAny])
def auth_login(request):
    global active_token

    username = request.data.get("username")
    password = request.data.get("password")

    if username == FIXED_USERNAME and password == FIXED_PASSWORD:
        # Generate token
        active_token = secrets.token_hex(24)
        return Response({
            "message": "Login successful",
            "access_token": active_token,
            "token_type": "Bearer"
        })

    return Response({"message": "Invalid credentials"}, status=401)


# ---------------- GET USERS (protected) ----------------
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
def get_users(request):
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)


# ---------------- ADD USER (protected) ----------------
@api_view(['POST'])
@authentication_classes([TokenAuthentication])
def add_user(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User added successfully!"})
    return Response(serializer.errors)
