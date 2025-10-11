from rest_framework_simplejwt.views import TokenRefreshView
from api.serializers import CustomTokenRefreshSerializer


class Refresh(TokenRefreshView):
    serializer_class = CustomTokenRefreshSerializer
