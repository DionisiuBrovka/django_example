
from django.urls import path, re_path, include
from .views import *

urlpatterns = [
    path('', catalog),
    path('divan/', catalog_divanov),
    path('divan/<int:pk>/', divan),
    path('divan/add/', add_divan),
    path('kover/', catalog_kovrov),
]
