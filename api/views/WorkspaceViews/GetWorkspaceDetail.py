from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Workspace
from api.serializers import WorkspaceSerializer


class GetWorkspaceDetail(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, workspace_id=None):
        """
        Kullanıcının erişebildiği tüm workspace'leri listeler.
        """
        if workspace_id is None:
            return Response(data={"status": {"code": 1, "message": "Workspace id is required"}, "data": None}, status=status.HTTP_400_BAD_REQUEST)
        workspaces = Workspace.objects.filter(workspaceusers__user=request.user, id=workspace_id)
        serializer = WorkspaceSerializer(workspaces, many=True)
        return Response(data={"status": {"code": 0, "message": "success"}, "data": serializer.data}, status=status.HTTP_200_OK)