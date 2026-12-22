from django.db import models
import uuid

class Service(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField('Nom du service', max_length=200)
    content = models.TextField('Description', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Subscribe(models.Model):
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, related_name="suscribes")
    full_name = models.CharField("Nom complet", max_length=100)
    phone_number = models.CharField("Téléphone", max_length=15)
    created_at = models.DateTimeField("Date de création", auto_now_add=True)

    def __str__(self):
        service_name = self.service.name if self.service else "Unavailable service"
        return f'{self.full_name} a souscrit au service {service_name}'
    