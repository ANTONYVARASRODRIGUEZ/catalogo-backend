from rest_framework import viewsets
from .models import Auto, Concesionario
from .serializers import AutoSerializer, ConcesionarioSerializer

class ConcesionarioViewSet(viewsets.ModelViewSet):
    queryset = Concesionario.objects.all()
    serializer_class = ConcesionarioSerializer


class AutoViewSet(viewsets.ModelViewSet):
    queryset = Auto.objects.all()
    serializer_class = AutoSerializer
