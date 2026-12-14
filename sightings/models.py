from django.db import models
from django.contrib.auth.models import User

class Sighting(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    species_name = models.CharField(max_length=100)
    location = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='sightings/', blank=True, null=True)
    notes = models.TextField(blank=True)
    spotted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.species_name} ({self.location})"
