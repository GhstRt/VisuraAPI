from rest_framework import serializers
from api.models import WorkspaceUsers


class WorkspaceUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkspaceUsers
        fields = "__all__"