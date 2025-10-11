from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.conf import settings
from api.models import File
import os


class DeleteFile(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, file_id):
        """
        File'ı siler (hem database'den hem disk'ten)
        """
        try:
            file_obj = File.objects.get(id=file_id, workspace__workspaceusers__user=request.user)
            
            # File path'i oluştur
            file_path = os.path.join(settings.MEDIA_ROOT, file_obj.file_path)
            
            # Disk'ten file'ı sil
            if os.path.exists(file_path):
                os.remove(file_path)
            
            # Database'den file'ı sil
            file_obj.delete()
            
            return Response(
                data={"status": {"code": 0, "message": "File deleted successfully"}, "data": None}, 
                status=status.HTTP_200_OK
            )
            
        except File.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "File not found"}, "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                data={"status": {"code": 1, "message": f"Delete failed: {str(e)}"}, "data": None}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )