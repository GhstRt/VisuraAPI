from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Generation
from api.serializers import GenerationSerializer
from api.modules import check_process


class CheckGeneration(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, generation_id=None):
        """
        Belirli bir generation'ın durumunu kontrol eder veya kullanıcının erişebildiği tüm generation'ları listeler.
        """
        if generation_id:
            try:
                generation = Generation.objects.get(
                    id=generation_id, 
                    workspace__workspaceusers__user=request.user
                )
                
                # FAL AI'dan generation durumunu kontrol et
                status_response = check_process(settings.API_KEY, generation.model, generation.request_id)
                
                if status_response:
                    # Generation'ı güncelle (eğer status değiştiyse)
                    generation_data = {
                        'status': status_response.get('status', 'pending')
                    }
                    serializer = GenerationSerializer(generation, data=generation_data, partial=True)
                    if serializer.is_valid():
                        serializer.save()
                    
                    # Status bilgisini response'a ekle
                    response_data = serializer.data.copy()
                    response_data['fal_status'] = status_response
                    
                    return Response(
                        data={"status": {"code": 0, "message": "success"}, "data": response_data}, 
                        status=status.HTTP_200_OK
                    )
                else:
                    return Response(
                        data={"status": {"code": 1, "message": "Failed to check generation status"}, "data": None}, 
                        status=status.HTTP_500_INTERNAL_SERVER_ERROR
                    )
            except Generation.DoesNotExist:
                return Response(
                    data={"status": {"code": 1, "message": "Generation not found"}, "data": None}, 
                    status=status.HTTP_404_NOT_FOUND
                )
        else:
            generations = Generation.objects.filter(workspace__workspaceusers__user=request.user)
            serializer = GenerationSerializer(generations, many=True)
            return Response(
                data={"status": {"code": 0, "message": "success"}, "data": serializer.data}, 
                status=status.HTTP_200_OK
            )
