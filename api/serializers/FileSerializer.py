from rest_framework import serializers
from api.models import File, Workspace, Product, Project, Generation
from django.conf import settings
import os


class FileSerializer(serializers.ModelSerializer):
    # İlişkili objelerin detaylarını da göstermek için
    workspace_name = serializers.CharField(source='workspace.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    project_name = serializers.CharField(source='project.name', read_only=True)
    
    # File URL'lerini oluşturmak için
    file_url = serializers.SerializerMethodField()
    download_url = serializers.SerializerMethodField()
    view_url = serializers.SerializerMethodField()
    
    # File boyutunu human readable format'ta göstermek için
    file_size_human = serializers.SerializerMethodField()
    
    # File adını path'den çıkarmak için
    filename = serializers.SerializerMethodField()
    
    # File extension'ını almak için
    file_extension = serializers.SerializerMethodField()
    
    # File'ın var olup olmadığını kontrol etmek için
    file_exists = serializers.SerializerMethodField()
    
    class Meta:
        model = File
        fields = [
            'id',
            'workspace',
            'workspace_name',
            'product', 
            'product_name',
            'project',
            'project_name',
            'generation',
            'file_path',
            'filename',
            'file_extension',
            'file_size',
            'file_size_human',
            'file_type',
            'file_url',
            'download_url',
            'view_url',
            'file_exists',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_file_url(self, obj):
        """File'ın tam URL'ini döndürür"""
        return f"{settings.MEDIA_URL}{obj.file_path}"
    
    def get_download_url(self, obj):
        """File indirme URL'ini döndürür"""
        return f"{settings.API_URL}/files/{obj.id}/download/"
    
    def get_view_url(self, obj):
        """File görüntüleme URL'ini döndürür"""
        return f"{settings.API_URL}/files/{obj.id}/view/"
    
    def get_file_size_human(self, obj):
        """File boyutunu human readable format'ta döndürür"""
        size = obj.file_size
        if size < 1024:
            return f"{size} B"
        elif size < 1024 * 1024:
            return f"{size / 1024:.1f} KB"
        elif size < 1024 * 1024 * 1024:
            return f"{size / (1024 * 1024):.1f} MB"
        else:
            return f"{size / (1024 * 1024 * 1024):.1f} GB"
    
    def get_filename(self, obj):
        """File adını path'den çıkarır"""
        return os.path.basename(obj.file_path)
    
    def get_file_extension(self, obj):
        """File extension'ını döndürür"""
        return os.path.splitext(obj.file_path)[1].lower()
    
    def get_file_exists(self, obj):
        """File'ın disk'te var olup olmadığını kontrol eder"""
        file_path = os.path.join(settings.MEDIA_ROOT, obj.file_path)
        return os.path.exists(file_path)
    
    def validate(self, data):
        """Custom validation"""
        # Eğer project belirtilmişse, product ile uyumlu olmalı
        if data.get('project') and data.get('product'):
            if data['project'].product != data['product']:
                raise serializers.ValidationError("Project must belong to the specified product")
        
        return data