from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Project


class DeleteProject(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, project_id):
        """
        Belirtilen project'i siler.
        """
        # Project'i bul ve kullanıcının erişimi var mı kontrol et
        try:
            project = Project.objects.get(id=project_id, workspace__workspaceusers__user=request.user)
            project.delete()
            return Response(
                data={"status": {"code": 0, "message": "Project deleted successfully"}, "data": None}, 
                status=status.HTTP_200_OK
            )
        except Project.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Project not found"}, "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
