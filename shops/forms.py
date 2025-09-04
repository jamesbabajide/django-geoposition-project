from django import forms
from .models import Shop
from geoposition.widgets import GeopositionWidget
from geoposition.fields import GeopositionField
from django.contrib.gis.geos import Point


class ShopForm(forms.ModelForm):
    lat = forms.FloatField(label='Longitude')
    lon = forms.FloatField(label='Latitude')
    
    class Meta:
        model = Shop
        fields = ['name', 'description', 'address', 'lat', 'lon']
        # widgets = {
        #     'location': GeopositionWidget
        # }
    def save(self, commit = True):
        instance = super().save(commit=False)
        lon = self.cleaned_data['lon']
        lat = self.cleaned_data['lat']
        instance.location = Point(lon, lat, srid=4326)
        if commit:
            instance.save()
        return instance