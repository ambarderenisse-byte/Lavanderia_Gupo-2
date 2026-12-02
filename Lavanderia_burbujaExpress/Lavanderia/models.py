from django.db import models
from django.utils import choices


# Create your models here.
class Sucursal (models.Model):
    direccion = models.CharField(max_length=100)
    telefono = models.IntegerField()

    def __str__(self):
        return self.direccion


class Servicio (models.Model):
    TIPO_SERVICIO = [
        ('Lavado', 'Lavado'),
        ('Planchado', 'Planchado'),
        ('Lavado en seco', 'Lavado en seco')
    ]
    nombre = models.CharField(max_length=50, choices= TIPO_SERVICIO)
    precio_por_kilo = models.DecimalField(max_digits=6,decimal_places=2)

    def __str__(self):
        return self.nombre


class Cliente (models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.IntegerField()
    cedula = models.IntegerField()
    email= models.EmailField()


    def __str__(self):
        return self.nombre

class Orden (models.Model):
    ESTADO_DE_ORDEN = [
        ('Recibida', 'Recibida'),
        ('En proceso', 'En proceso'),
        ('Lista', 'Lista'),
        ('Entregada', 'Entregada'),
    ]
    fecha = models.DateTimeField(auto_now_add=True)
    peso_kilos = models.DecimalField(max_digits=5, decimal_places=2)
    estado = models.CharField(max_length=10, choices=ESTADO_DE_ORDEN, default='Recibida')
    sucursal=models.ForeignKey(Sucursal, on_delete=models.SET_NULL, null=True)
    servicio=models.ForeignKey(Servicio, on_delete=models.SET_NULL, null=True)
    cliente=models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True)


