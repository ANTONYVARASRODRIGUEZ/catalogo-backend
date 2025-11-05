from django.db import models

class Concesionario(models.Model):
    nombre = models.CharField(max_length=200)
    ubicacion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20, blank=True)
    logo = models.ImageField(upload_to='concesionarios/', blank=True, null=True)

    def __str__(self):
        return self.nombre


class Auto(models.Model):
    modelo = models.CharField(max_length=200)
    marca = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    año = models.PositiveIntegerField()
    imagen = models.ImageField(upload_to='autos/', null=True, blank=True)
    concesionario = models.ForeignKey(Concesionario, on_delete=models.CASCADE, related_name='autos')

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.año})"
