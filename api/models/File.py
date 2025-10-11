from django.db import models
from .Workspace import Workspace
from .Project import Project
from .Product import Product
from .Generation import Generation


class File(models.Model):
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True, default=None)
    generation = models.ForeignKey(Generation, on_delete=models.CASCADE, null=True, default=None)
    file_path = models.TextField()
    file_size = models.IntegerField()
    file_type = models.CharField(max_length=10, choices=[('image', 'image'), ('video', 'video')], default='image')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)