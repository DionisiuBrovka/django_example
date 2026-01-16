from django.db import models

# Create your models here.
class Divan(models.Model):
    name = models.CharField(max_length=255, verbose_name='Название дивана')
    price = models.PositiveIntegerField(verbose_name="Цена дивана")
    desc = models.TextField(null=True)