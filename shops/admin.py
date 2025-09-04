from django.contrib import admin
# from django.contrib.gis.admin.options import OSMGeoAdmin
from django.contrib.gis import admin as gis_admin
from .models import Shop


@admin.register(Shop)
class ShopAdmin(gis_admin.GISModelAdmin):
    pass    
    list_display = ('name', 'address')
    search_fields = ('name', 'address')