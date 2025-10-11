from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from api.models import Generation
from api.serializers import GenerationSerializer
from api.modules import get_result


class ResultGeneration(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, generation_id):
        """
        Belirli bir generation'ın sonucunu FAL AI'dan getirir.
        """
        try:
            generation = Generation.objects.get(
                id=generation_id, 
                workspace__workspaceusers__user=request.user
            )
            
            # FAL AI'dan generation sonucunu getir
            result_response = get_result(settings.API_KEY, generation.model, generation.request_id)
            
            if result_response:
                # Generation'ı sonuçlarla güncelle
                generation_data = {
                    'status': result_response.get('status', 'completed'),
                    'result_data': result_response  # Sonuç verilerini sakla
                }
                serializer = GenerationSerializer(generation, data=generation_data, partial=True)
                if serializer.is_valid():
                    serializer.save()
                
                # FAL AI sonucunu response'a ekle
                response_data = serializer.data.copy()
                response_data['fal_result'] = result_response
                
                return Response(
                    data={"status": {"code": 0, "message": "success"}, "data": response_data}, 
                    status=status.HTTP_200_OK
                )
            else:
                return Response(
                    data={"status": {"code": 1, "message": "Failed to get generation result"}, "data": None}, 
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        except Generation.DoesNotExist:
            return Response(
                data={"status": {"code": 1, "message": "Generation not found"}, "data": None}, 
                status=status.HTTP_404_NOT_FOUND
            )

