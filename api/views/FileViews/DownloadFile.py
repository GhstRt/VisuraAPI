from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.http import FileResponse, Http404
from django.conf import settings
from api.models import File
import os


class DownloadFile(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, file_id):
        """
        File'ı indirir
        """
        try:
            file_obj = File.objects.get(id=file_id, workspace__workspaceusers__user=request.user)
            
            # File path'i oluştur
            file_path = os.path.join(settings.MEDIA_ROOT, file_obj.file_path)
            
            # File var mı kontrol et
            if not os.path.exists(file_path):
                return Response(
                    data={"status": {"code": 1, "message": "File not found on disk"}, "data": None}, 
                    status=status.HTTP_404_NOT_FOUND
                )
            
            # File'ı response olarak döndür
            response = FileResponse(
                open(file_path, 'rb'),
                as_attachment=True,  # İndirme için
                filename=os.path.basename(file_obj.file_path)
            )
            
            # Content-Type ayarla
            if file_obj.file_type == 'image':
                response['Content-Type'] = 'image/*'
            elif file_obj.file_type == 'video':
                response['Content-Type'] = 'video/*'
            
            return response
            
        except File.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "File not found"}, "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                data={"status": {"code": 1, "message": f"Download failed: {str(e)}"}, "data": None}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )