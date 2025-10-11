from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Product
from api.serializers import ProductSerializer


class GetProduct(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, product_id=None):
        """
        Belirli bir product'ın detayını getirir veya kullanıcının erişebildiği tüm product'ları listeler.
        """
        if product_id:
            # Belirli bir product'ın detayını getir
            try:
                product = Product.objects.get(id=product_id, workspace__workspaceusers__user=request.user)
                serializer = ProductSerializer(product)
                return Response(
                    data={"status": {"code": 0, "message": "success"}, "data": serializer.data}, 
                    status=status.HTTP_200_OK
                )
            except Product.DoesNotExist:
                return Response(
                    data={"status": {"code": 1, "message": "Product not found"}, "data": None}, 
                    status=status.HTTP_404_NOT_FOUND
                )
        else:
            # Kullanıcının erişebildiği tüm product'ları listele
            products = Product.objects.filter(workspace__workspaceusers__user=request.user)
            serializer = ProductSerializer(products, many=True)
            return Response(
                data={"status": {"code": 0, "message": "success"}, "data": serializer.data}, 
                status=status.HTTP_200_OK
            )