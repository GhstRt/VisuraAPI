from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Workspace
from api.serializers import WorkspaceSerializer


class GetWorkspace(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        Kullanıcının erişebildiği tüm workspace'leri listeler.
        """
        workspaces = Workspace.objects.filter(workspaceusers__user=request.user)
        serializer = WorkspaceSerializer(workspaces, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)