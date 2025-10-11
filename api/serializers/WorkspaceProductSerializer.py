from rest_framework import serializers
from api.models import Workspace, Product
from .ProductSerializer import ProductSerializer


class WorkspaceProductSerializer(serializers.ModelSerializer):
    products = serializers.SerializerMethodField()

    class Meta:
        model = Workspace
        fields = "__all__"

    def get_products(self, obj):
        products = Product.objects.filter(workspace=obj)
        serializer = ProductSerializer(products, many=True)
        return serializer.data