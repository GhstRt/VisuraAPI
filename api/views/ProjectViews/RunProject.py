from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Project, Generation
from api.serializers import GenerationSerializer
from api.modules import send_request


class RunProject(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, project_id):
        """
        Projeyi çalıştırır ve AI generation başlatır.
        """
        # Kullanıcının bu workspace'e erişimi var mı kontrol et
        try:
            project = Project.objects.get(id=project_id, workspace__workspaceusers__user=request.user)
        except Project.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Project not found"}, "data": None},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Required fields kontrolü
        prompt = request.data.get('prompt')
        image_url = request.data.get('image_url')
        model_name = request.data.get('model_name')
        
        if not prompt or not image_url or not model_name:
            return Response(
                data={"status": {"code": 1, "message": "prompt, image_url and model_name are required"}, "data": None},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # FAL AI request gönder
            request_id = send_request(model_name, settings.API_KEY, image_url, prompt)
            
            if not request_id:
                return Response(
                    data={"status": {"code": 1, "message": "Failed to start generation"}, "data": None},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

            generation = Generation.objects.create(
                project=project,
                workspace=project.workspace,
                product=project.product,
                prompt=prompt,
                request_id=request_id,
                model=model_name
            )

            serializer = GenerationSerializer(generation)

            return Response(
                data={"status": {"code": 0, "message": "Project Running"}, "data": serializer.data}, 
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                data={"status": {"code": 1, "message": f"Error: {str(e)}"}, "data": None},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
