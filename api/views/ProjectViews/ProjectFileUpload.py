from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from api.models import File, Workspace, Product, Project
from api.serializers import FileSerializer
import os
from django.conf import settings


class ProjectFileUpload(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, workspace_id, product_id, project_id):
        """
        Project'e file upload endpoint
        - workspace_id: Hangi workspace'e ait
        - product_id: Hangi product'a ait
        - project_id: Hangi project'e ait
        """
        # Workspace erişim kontrolü
        try:
            workspace = Workspace.objects.get(
                id=workspace_id, 
                workspaceusers__user=request.user
            )
        except Workspace.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Workspace not found or access denied"}, 
                      "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Product kontrolü
        try:
            product = Product.objects.get(id=product_id, workspace=workspace)
        except Product.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Product not found in this workspace"}, 
                      "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Project kontrolü
        try:
            project = Project.objects.get(id=project_id, workspace=workspace, product=product)
        except Project.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Project not found in this workspace/product"}, 
                      "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # File kontrolü
        if 'file' not in request.FILES:
            return Response(
                data={"status": {"code": 1, "message": "No file provided"}, "data": None}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        uploaded_file = request.FILES['file']
        
        # File type kontrolü
        file_extension = uploaded_file.name.split('.')[-1].lower()
        allowed_image_extensions = ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp']
        allowed_video_extensions = ['mp4', 'avi', 'mov', 'wmv', 'flv', 'webm']
        
        if file_extension in allowed_image_extensions:
            file_type = 'image'
        elif file_extension in allowed_video_extensions:
            file_type = 'video'
        else:
            return Response(
                data={"status": {"code": 1, "message": "Unsupported file type"}, "data": None}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # File boyutu kontrolü (örnek: 50MB)
        max_size = 50 * 1024 * 1024  # 50MB
        if uploaded_file.size > max_size:
            return Response(
                data={"status": {"code": 1, "message": "File too large. Maximum size is 50MB"}, 
                      "data": None}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # File kaydetme
        try:
            # File path oluştur
            file_path = f"uploads/{workspace_id}/products/{product_id}/projects/{project_id}/"
            
            # Dosya adını güvenli hale getir
            safe_filename = f"{request.user.id}_{uploaded_file.name}"
            full_path = os.path.join(settings.MEDIA_ROOT, file_path)
            os.makedirs(full_path, exist_ok=True)
            
            # File'ı kaydet
            with open(os.path.join(full_path, safe_filename), 'wb+') as destination:
                for chunk in uploaded_file.chunks():
                    destination.write(chunk)
            
            # Database'e kaydet
            file_obj = File.objects.create(
                workspace=workspace,
                product=product,
                project=project,  # Project'e ait
                file_path=os.path.join(file_path, safe_filename),
                file_size=uploaded_file.size,
                file_type=file_type
            )
            
            serializer = FileSerializer(file_obj)
            return Response(
                data={"status": {"code": 0, "message": "File uploaded successfully to project"}, 
                      "data": serializer.data}, 
                status=status.HTTP_201_CREATED
            )
            
        except Exception as e:
            return Response(
                data={"status": {"code": 1, "message": f"File upload failed: {str(e)}"}, 
                      "data": None}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )