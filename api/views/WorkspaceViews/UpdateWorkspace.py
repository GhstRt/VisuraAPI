from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from api.models import Workspace, WorkspaceUsers
from api.serializers import WorkspaceSerializer


class UpdateWorkspace(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        """
        Kullanıcının erişim izni olan workspace'i döndürür.
        """
        workspace = get_object_or_404(Workspace, pk=pk)
        if not WorkspaceUsers.objects.filter(workspace=workspace, user=user).exists():
            return None
        return workspace

    def patch(self, request, workspace_id):
        """
        Workspace bilgilerini günceller (sadece OWNER veya ADMIN).
        """
        workspace = self.get_object(workspace_id, request.user)
        if not workspace:
            return Response({"error": "Erişim izniniz yok."}, status=status.HTTP_403_FORBIDDEN)

        # Rol kontrolü
        user_role = WorkspaceUsers.objects.filter(workspace=workspace, user=request.user).first()
        if not user_role or user_role.role not in ["OWNER", "ADMIN"]:
            return Response({"error": "Bu işlemi yapma yetkiniz yok."}, status=status.HTTP_403_FORBIDDEN)

        serializer = WorkspaceSerializer(workspace, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
