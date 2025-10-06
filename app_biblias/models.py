from django.db import models

# Create your models here.
class Biblias(models.Model):
    version = models.CharField(max_length=100)
    precio_base_usd = models.DecimalField(max_digits=10, decimal_places=2)
    formato = models.CharField(max_length=100)

#es para el administrador

    def __str__(self):
        return f"{self.version} {self.precio_base_usd}:{self.formato}"