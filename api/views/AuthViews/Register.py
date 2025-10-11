from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from api.models import User
from api.serializers import UserSerializer


class Register(APIView):
    def post(self, request):
        data = request.data
        username = data.get('username')
        password = data.get('password')
        email = data.get('email')
        name = data.get('name', '')

        if not username or not password or not email:
            return Response({"status": {"code": 1, "message": "username, password and email required"}, "data": {}},
                            status=status.HTTP_200_OK)

        if User.objects.filter(username=username).exists():
            return Response({"status": {"code": 1, "message": "this username already taken"}, "data": {}},
                            status=status.HTTP_200_OK)

        # UserManager'ın create_user method'unu kullan - doğru yol!
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,  # Plain password gönder, UserManager hash'leyecek
            name=name
        )

        serializer = UserSerializer(user)

        return Response({"status": {"code": 0, "message": "success"}, "data": serializer.data}, status=status.HTTP_200_OK)
