from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import File
from api.serializers import FileSerializer


class GetFile(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, file_id=None, workspace_id=None, product_id=None, project_id=None):
        """
        File bilgilerini getirir veya filtreli liste döner
        - file_id: Belirli bir file'ın bilgilerini getir
        - workspace_id: Workspace'e ait file'ları listele
        - product_id: Product'a ait file'ları listele  
        - project_id: Project'e ait file'ları listele
        """
        if file_id:
            # Belirli bir file'ın bilgilerini getir
            try:
                file_obj = File.objects.get(id=file_id, workspace__workspaceusers__user=request.user)
                serializer = FileSerializer(file_obj)
                return Response(
                    data={"status": {"code": 0, "message": "success"}, "data": serializer.data}, 
                    status=status.HTTP_200_OK
                )
            except File.DoesNotExist:
                return Response(
                    data={"status": {"code": 1, "message": "File not found"}, "data": None}, 
                    status=status.HTTP_404_NOT_FOUND
                )
        else:
            # Filtreli file listesi
            files = File.objects.filter(workspace__workspaceusers__user=request.user)
            
            if workspace_id:
                files = files.filter(workspace_id=workspace_id)
            if product_id:
                files = files.filter(product_id=product_id)
            if project_id:
                files = files.filter(project_id=project_id)
            
            serializer = FileSerializer(files, many=True)
            return Response(
                data={"status": {"code": 0, "message": "success"}, "data": serializer.data}, 
                status=status.HTTP_200_OK
            )