from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Project
from api.serializers import ProjectSerializer


class UpdateProject(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, project_id):
        """
        Belirtilen project'i günceller.
        """
        # Project'i bul ve kullanıcının erişimi var mı kontrol et
        try:
            project = Project.objects.get(id=project_id, workspace__workspaceusers__user=request.user)
        except Project.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Project not found"}, "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Request data'sından workspace, product ve created_by'ı çıkar (değiştirilmemeli)
        data = request.data.copy()
        if 'workspace' in data:
            del data['workspace']
        if 'product' in data:
            del data['product']
        if 'created_by' in data:
            del data['created_by']
        
        serializer = ProjectSerializer(project, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                data={"status": {"code": 0, "message": "Project updated successfully"}, "data": serializer.data}, 
                status=status.HTTP_200_OK
            )
        else:
            return Response(
                data={"status": {"code": 1, "message": "Validation error", "errors": serializer.errors}, "data": None}, 
                status=status.HTTP_400_BAD_REQUEST
            )
