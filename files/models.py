from django.db import models

class Arquivo(models.Model):
    name = models.CharField(max_length=255)
    extension = models.CharField(max_length=20, blank=True)
    type = models.CharField(max_length=50, blank=True)
    folder = models.CharField(max_length=100, blank=True)
    url = models.CharField(max_length=500)
    hash = models.CharField(max_length=64, blank=True, default="")
    size = models.BigIntegerField(default=0)  # bytes
    width = models.PositiveIntegerField(null=True, blank=True)
    height = models.PositiveIntegerField(null=True, blank=True)
    modified = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
