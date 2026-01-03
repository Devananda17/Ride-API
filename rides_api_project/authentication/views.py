from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.response import Response

from django.contrib.auth import authenticate

from rest_framework import status

from .serializers import UserSerializer


class RegisterView(APIView):

    def post(self, request):

        serializer = UserSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response({"message": "User registered successfully"}, status=201)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):

    def post(self, request):

        username = request.data.get('username')

        password = request.data.get('password')

        if not username or not password:

            return Response({"error": "Username and password required"}, status=400)

        user = authenticate(username=username, password=password)

        if user:

            return Response({"message": f"Welcome {user.username}"}, status=200)
        
        else:
            
            return Response({"error": "Invalid credentials"}, status=401)

