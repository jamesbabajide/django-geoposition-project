from django.contrib.gis.db import models
# from django.contrib.gis.db import models as gis_models

class Shop(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    address = models.CharField(max_length=255)
    location = models.PointField(geography=True, srid=4326)        #long and lat
    # location = gis_models.PointField()
    
    
    def __str__(self):
        return self.name