from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from api.models import User
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken


class CustomTokenRefreshSerializer(TokenRefreshSerializer):
    def validate(self, attrs):
        try:
            data = super().validate(attrs)

            access = AccessToken(data.get('access'))
            user_id = access['user_id']
            user = User.objects.get(id=user_id)

            data["username"] = user.username
            data["email"] = user.email
            data["name"] = user.name
            data["last_login"] = user.last_login

            return {
                "status": {"code": 200, "message": "success"},
                "data": data,
            }

        except (InvalidToken, TokenError):
            return {
                "status": {"code": 455, "message": "Refresh token expired or invalid"},
                "data": {}
            }
