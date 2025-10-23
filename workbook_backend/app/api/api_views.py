from ..models import DisasterEvent, DisasterCategory, Equipment
from .serializers import DisasterCategorySerializer, DisasterEventSerializer, EquipmentSerializer
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework import status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .filters import DisasterFilter, EquipmentFilter


class DisasterCategoryListView(ListAPIView):
    serializer_class = DisasterCategorySerializer
    queryset = DisasterCategory.objects.all()


class DisasterEventListView(ListAPIView):
    serializer_class = DisasterEventSerializer
    queryset = DisasterEvent.objects.all()

    filter_backends = [DjangoFilterBackend]
    filterset_class = DisasterFilter

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    
    

class DisasterEventDetailView(RetrieveAPIView):
    serializer_class = DisasterEventSerializer
    queryset = DisasterEvent.objects.all()
    lookup_field = 'pk'

    def patch(self, request, *args, **kwargs):
        try:
            instance = self.get_queryset().get(pk=kwargs['pk'])
        except DisasterEvent.DoesNotExist:
            return Response({"error": "Объект не найден"}, status=status.HTTP_404_NOT_FOUND)

        serializer = self.get_serializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, *args, **kwargs):
        instance = self.get_queryset().get(pk=kwargs['pk'])
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class EquipmentForMapListView(ListAPIView):
    queryset = Equipment.objects.exclude(latitude__isnull=True).exclude(longitude__isnull=True)
    serializer_class = EquipmentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = EquipmentFilter
    