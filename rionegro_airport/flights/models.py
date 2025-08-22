from django.core.validators import MinValueValidator
from django.db import models

class Flight(models.Model):
    TYPE_NATIONAL = 'Nacional'
    TYPE_INTERNATIONAL = 'Internacional'
    TYPE_CHOICES = [(TYPE_NATIONAL, 'Nacional'), (TYPE_INTERNATIONAL, 'Internacional')]

    name = models.CharField('nombre', max_length=100)
    type = models.CharField('tipo', max_length=14, choices=TYPE_CHOICES)
    price = models.DecimalField('precio', max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])

    class Meta:
        ordering = ['price']
        verbose_name = 'vuelo'
        verbose_name_plural = 'vuelos'

    def __str__(self):
        return f"{self.name} ({self.type}) - ${self.price}"
