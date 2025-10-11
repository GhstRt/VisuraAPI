from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Product


class DeleteProduct(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, product_id):
        """
        Belirtilen product'ı siler.
        """
        # Product'ı bul ve kullanıcının erişimi var mı kontrol et
        try:
            product = Product.objects.get(id=product_id, workspace__workspaceusers__user=request.user)
            product.delete()
            return Response(
                data={"status": {"code": 0, "message": "Product deleted successfully"}, "data": None}, 
                status=status.HTTP_200_OK
            )
        except Product.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Product not found"}, "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )