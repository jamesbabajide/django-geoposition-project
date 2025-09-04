from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.gis.geos import Point
from django.contrib.gis.db.models.functions import Distance
from .models import Shop
from .forms import ShopForm
from django.contrib import messages

import os
from dotenv import load_dotenv
load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')


# def home(request):
#     return render(request, "/home.html")

def nearby_shops_api(request):
    lat = float(request.GET.get('lat'))
    lon = float(request.GET.get('lon'))
    radius_km = float(request.GET.get('radius', 5))
    user_point = Point(lon, lat, srid=4326)
    
    qs = Shop.objects.annotate(
        distance=Distance('location', user_point)
    ).filter(distance__lte=radius_km * 1000).order_by('distance')
    
    data = [
        {'name': s.name, 'address': s.address,'description': s.description,
        'lat': s.location.x, 'lon': s.location.y}
        for s in qs
    ]
    return JsonResponse(data, safe=False)


def shop_map(request):
    return render(request, 'shops/shop_map.html')

def nearby_page(request):
    return render(request, 'shops/nearby.html')

def shop_list(request):
    shops = Shop.objects.all()
    return render(request, 'shops/shop_list.html', {'shops':shops})

def shop_create(request):
    if request.method == 'POST':
        form = ShopForm(request.POST)
        if form.is_valid():
            shop = form.save()
            messages.success(request, f"Shop '{shop.name}'created. ")
            return redirect('shop_list')
        else:
            print(form.errors)
    else:
        form = ShopForm()
    return render(request, 'shops/shop_form.html', {'form':form})

 # form_input = form.save(commit=False)
            # form_input.save()
            