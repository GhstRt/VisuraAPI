from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Project, Workspace, Product
from api.serializers import ProjectSerializer


class CreateProject(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, workspace_id, product_id):
        """
        Belirtilen workspace ve product'a yeni bir project oluşturur.
        """
        # Kullanıcının bu workspace'e erişimi var mı kontrol et
        try:
            workspace = Workspace.objects.get(
                id=workspace_id, 
                workspaceusers__user=request.user
            )
        except Workspace.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Workspace not found or access denied"}, "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Product'ın bu workspace'e ait olduğunu kontrol et
        try:
            product = Product.objects.get(id=product_id, workspace=workspace)
        except Product.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Product not found in this workspace"}, "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Request data'sına workspace_id, product_id ve created_by ekle
        data = request.data.copy()
        data['workspace'] = workspace_id
        data['product'] = product_id
        data['created_by'] = request.user.id
        
        serializer = ProjectSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                data={"status": {"code": 0, "message": "Project created successfully"}, "data": serializer.data}, 
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                data={"status": {"code": 1, "message": "Validation error", "errors": serializer.errors}, "data": None}, 
                status=status.HTTP_400_BAD_REQUEST
            )
