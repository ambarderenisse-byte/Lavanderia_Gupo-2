from django.contrib import admin

import Lavanderia
from Lavanderia.models import Servicio, Sucursal, Cliente, Orden

# Register your models here.
admin.site.register(Servicio)
admin.site.register(Sucursal)
admin.site.register(Cliente)
admin.site.register(Orden)
