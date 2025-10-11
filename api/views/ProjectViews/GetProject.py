from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Project
from api.serializers import ProjectSerializer


class GetProject(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, project_id=None):
        """
        Belirli bir project'in detayını getirir veya kullanıcının erişebildiği tüm project'leri listeler.
        """
        if project_id:
            try:
                project = Project.objects.get(id=project_id, workspace__workspaceusers__user=request.user)
                serializer = ProjectSerializer(project)
                return Response(
                    data={"status": {"code": 0, "message": "success"}, "data": serializer.data}, 
                    status=status.HTTP_200_OK
                )
            except Project.DoesNotExist:
                return Response(
                    data={"status": {"code": 1, "message": "Project not found"}, "data": None}, 
                    status=status.HTTP_404_NOT_FOUND
                )
        else:
            projects = Project.objects.filter(workspace__workspaceusers__user=request.user)
            serializer = ProjectSerializer(projects, many=True)
            return Response(
                data={"status": {"code": 0, "message": "success"}, "data": serializer.data}, 
                status=status.HTTP_200_OK
            )
