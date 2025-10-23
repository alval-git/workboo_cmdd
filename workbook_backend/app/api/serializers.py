from rest_framework import serializers
from ..models import DisasterCategory, DisasterEvent, Equipment
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework import status

class DisasterCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = DisasterCategory
        fields = '__all__'


class DisasterEventSerializer(serializers.ModelSerializer):

    class Meta:
        model = DisasterEvent
        fields = '__all__'




class EquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipment
        fields = '__all__'
    