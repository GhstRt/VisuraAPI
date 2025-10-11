from rest_framework import serializers
from api.models import Project, File, Generation
from .GenerationSerializer import GenerationSerializer
from .FileSerializer import FileSerializer


class ProjectSerializer(serializers.ModelSerializer):
    files = serializers.SerializerMethodField()
    generations = serializers.SerializerMethodField()
    class Meta:
        model = Project
        fields = "__all__"

    def get_files(self, obj):
        files = File.objects.filter(project=obj)
        serializer = FileSerializer(files, many=True)
        return serializer.data

    def get_generations(self, obj):
        generations = Generation.objects.filter(project=obj)
        serializer = GenerationSerializer(generations, many=True)
        return serializer.data