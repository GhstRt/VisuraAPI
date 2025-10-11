from rest_framework import serializers
from api.models import Product, File, Project
from .ProjectSerializer import ProjectSerializer
from .FileSerializer import FileSerializer


class ProductSerializer(serializers.ModelSerializer):
    files = serializers.SerializerMethodField()
    projects = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = "__all__"

    def get_files(self, obj):
        files = File.objects.filter(product=obj)
        serializer = FileSerializer(files, many=True)
        return serializer.data

    def get_projects(self, obj):
        projects = Project.objects.filter(product=obj)
        serializer = ProjectSerializer(projects, many=True)
        return serializer.data