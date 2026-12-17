from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, logout, login
from django.contrib.auth.decorators import login_required

@api_view(['POST'])
def register_api_view(request):
    username = request.data.get('username')
    password1 = request.data.get('password1')
    password2 = request.data.get('password2')
    if not username or not password1:
        return Response({'error': 'Enter Username and Password '}, status=status.HTTP_400_BAD_REQUEST)
    if User.objects.filter(username = username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)
    if password1 != password2:
        return Response({'error': 'passwwords are not same'}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username = username, password=password1)
    return Response({'message': 'User created successfuly', 'username': username}, status=status.HTTP_201_CREATED)


@api_view(['POST'])
def login_api_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    if not username or not password:
        return Response({'error': 'Enter Username and Password'}, status=status.HTTP_400_BAD_REQUEST)
    
    user = authenticate(username = username, password = password)

    if user is not None:
        login(request, user)
        return Response({'message': "Login is successful"}, status=status.HTTP_200_OK)
    
    return Response({'error': 'User Not Exists'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@login_required
def api_logout_user(request):
    logout(request)
    return Response({'message': 'Logout successfuly'}, status=status.HTTP_200_OK)