from django.urls import path
from . import views
# from .views import home
from .views import shop_map

urlpatterns = [
    path('', views.shop_list, name='shop_list'),
    path('nearby/', views.nearby_page, name='nearby_page'),
    path('shop-map/', views.shop_map, name='shop_map'),
    path('api/nearby/', views.nearby_shops_api, name='nearby_shops_api'),
    path('add-shop/', views.shop_create, name='shop_create'),
]