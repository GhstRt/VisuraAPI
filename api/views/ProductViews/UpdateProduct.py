from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Product
from api.serializers import ProductSerializer


class UpdateProduct(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, product_id):
        """
        Belirtilen product'ı günceller.
        """
        # Product'ı bul ve kullanıcının erişimi var mı kontrol et
        try:
            product = Product.objects.get(id=product_id, workspace__workspaceusers__user=request.user)
        except Product.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Product not found"}, "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Request data'sından workspace'i çıkar (değiştirilmemeli)
        data = request.data.copy()
        if 'workspace' in data:
            del data['workspace']
        
        serializer = ProductSerializer(product, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                data={"status": {"code": 0, "message": "Product updated successfully"}, "data": serializer.data}, 
                status=status.HTTP_200_OK
            )
        else:
            return Response(
                data={"status": {"code": 1, "message": "Validation error", "errors": serializer.errors}, "data": None}, 
                status=status.HTTP_400_BAD_REQUEST
            )