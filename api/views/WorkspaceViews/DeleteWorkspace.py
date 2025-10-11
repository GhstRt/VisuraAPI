from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from api.models import Workspace, WorkspaceUsers


class DeleteWorkspace(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        """
        Kullanıcının erişim izni olan workspace'i döndürür.
        """
        workspace = get_object_or_404(Workspace, pk=pk)
        if not WorkspaceUsers.objects.filter(workspace=workspace, user=user).exists():
            return None
        return workspace

    def delete(self, request, pk):
        """
        Workspace siler (sadece OWNER).
        """
        workspace = self.get_object(pk, request.user)
        if not workspace:
            return Response({"error": "Erişim izniniz yok."}, status=status.HTTP_403_FORBIDDEN)

        user_role = WorkspaceUsers.objects.filter(workspace=workspace, user=request.user).first()
        if user_role.role != "OWNER":
            return Response({"error": "Bu workspace'i silme yetkiniz yok."}, status=status.HTTP_403_FORBIDDEN)

        workspace.delete()
        return Response({"message": "Workspace silindi."}, status=status.HTTP_204_NO_CONTENT)
