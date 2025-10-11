import uuid
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken, TokenError


class Logout(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if not refresh_token:
                return Response(
                    {"status": {"code": 400, "message": "Refresh token gerekli."}, "data": {}},
                    status=status.HTTP_200_OK,
                )

            token = RefreshToken(refresh_token)

            if uuid.UUID(token["user_id"]) != request.user.id:
                return Response(
                    {"status": {"code": 403, "message": "Bu refresh token size ait değil."}, "data": {}},
                    status=status.HTTP_403_FORBIDDEN,
                )

            token.blacklist()
            return Response(
                {"status": {"code": 200, "message": "success"}, "data": {}},
                status=status.HTTP_200_OK,
            )

        except TokenError:
            return Response(
                {"status": {"code": 401, "message": "Geçersiz veya süresi dolmuş refresh token."}, "data": {}},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        except Exception as e:
            return Response(
                {"status": {"code": 500, "message": f"Hata: {e}"}, "data": {}},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
