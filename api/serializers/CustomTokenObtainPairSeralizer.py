from datetime import datetime
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)

        user = self.user
        data["username"] = user.username
        data["email"] = user.email
        data["name"] = user.name
        data["id"] = user.id

        user.last_login = datetime.now()
        user.save()
        data["last_login"] = user.last_login

        return {"status": {"code": 200, "message": "success"}, "data": data}
