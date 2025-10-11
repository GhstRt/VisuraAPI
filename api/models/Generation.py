from django.db import models
from .Workspace import Workspace
from .Project import Project
from .Product import Product


class Generation(models.Model):
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    prompt = models.TextField()
    model = models.TextField()
    request_id = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)