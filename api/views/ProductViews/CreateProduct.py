from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Product, Workspace
from api.serializers import ProductSerializer


class CreateProduct(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, workspace_id):
        """
        Belirtilen workspace'e yeni bir product oluşturur.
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
        
        # Request data'sına workspace_id ekle
        data = request.data.copy()
        data['workspace'] = workspace_id
        
        # Category validation
        if 'category' not in data:
            return Response(
                data={"status": {"code": 1, "message": "Category is required"}, "data": None}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Geçerli category kontrolü
        valid_categories = [choice[0] for choice in Product.CATEGORY_CHOICES]
        if data['category'] not in valid_categories:
            return Response(
                data={"status": {"code": 1, "message": f"Invalid category. Valid categories: {valid_categories}"}, "data": None}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = ProductSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                data={"status": {"code": 0, "message": "Product created successfully"}, "data": serializer.data}, 
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                data={"status": {"code": 1, "message": "Validation error", "errors": serializer.errors}, "data": None}, 
                status=status.HTTP_400_BAD_REQUEST
            )