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
        Belirtilen workspace ve product'a yeni bir project oluşturur.
        """
        # Kullanıcının bu workspace'e erişimi var mı kontrol et
        try:
            project = Project.objects.get(id=project_id, workspace__user=request.user)
            prompt = request.data['prompt']
            image_url = request.data['image_url']
            model_name = request.data['model_name']

            request_id = send_request(model_name, settings.API_KEY, image_url, prompt)

            generation = Generation.objects.create(
                project=project,
                workspace=project.workspace,
                product=project.product,
                prompt=prompt,
                request_id=request_id,
                model=model_name
            )

            serializer = GenerationSerializer(generation)

            return Response(data={"status": {"code": 0, "message": "Project Running"}, "data": serializer.data}, status=status.HTTP_200_OK)

        except Project.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Project not found"}, "data": None},
                status=status.HTTP_404_NOT_FOUND
            )
