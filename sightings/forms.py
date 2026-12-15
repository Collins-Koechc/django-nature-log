from django import forms
from .models import Sighting

class SightingForm(forms.ModelForm):
    class Meta:
        model = Sighting
        fields = ['species_name', 'location', 'photo', 'notes']
def clean_species_name(self):
    name = self.cleaned_data['species_name'].strip()
    if len(name) < 3:
        raise form.validationError("Species name must be at least 3 characters long.")
    return name
