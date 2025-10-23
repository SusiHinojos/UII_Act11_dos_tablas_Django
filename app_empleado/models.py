from django.db import models
# Modelo para los Empleados
class Empleado(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    puesto = models.CharField(max_length=40)
    telefono = models.CharField(max_length=15)
    salario = models.DecimalField(max_digits=8, decimal_places=2)
    foto_empleado = models.ImageField(upload_to='img_artistas/', blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        verbose_name = "Empleado"
        verbose_name_plural = "Empleados"

# Modelo para los Restaurantes_y_tiendas
class Restaurante(models.Model):
    nombre = models.CharField(max_length=50)
    tipo = models.CharField(max_length=50)
    ubicacion = models.CharField(max_length=50)
    horario = models.CharField(max_length=50)
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE, related_name='restaurantes')

    def __str__(self):
        return f"{self.nombre} - {self.tipo}"

    class Meta:
        verbose_name = "Restaurante"
        verbose_name_plural = "Restaurantes y Tiendas"
