from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import WorkspaceUsers
from api.serializers import WorkspaceSerializer



class CreateWorkspace(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """
        Yeni bir workspace oluşturur ve kullanıcıyı OWNER olarak ekler.
        """
        serializer = WorkspaceSerializer(data=request.data)
        if serializer.is_valid():
            workspace = serializer.save()
            WorkspaceUsers.objects.create(
                workspace=workspace, user=request.user, role="OWNER"
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)