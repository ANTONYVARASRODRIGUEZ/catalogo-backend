from rest_framework import serializers
from .models import Auto, Concesionario

class ConcesionarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Concesionario
        fields = '__all__'


class AutoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Auto
        fields = '__all__'
