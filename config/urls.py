

from django.contrib import admin
from django.urls import path
from tiyatro import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.ana_sayfa, name='ana_sayfa'),
    path('oyun/<int:oyun_id>/', views.oyun_detay, name='oyun_detay'),
    path('bilet-al/', views.bilet_al, name='bilet_al'),
    path('odeme/', views.odeme, name='odeme'),
]
