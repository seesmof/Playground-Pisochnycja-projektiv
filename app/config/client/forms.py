from django import forms

from .models import Land


class CreateLandForm(forms.ModelForm):
    class Meta:
        model = Land
        fields = "__all__"
