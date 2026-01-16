from django.shortcuts import render, HttpResponse, redirect
from datetime import datetime
from .models import Divan


# Create your views here.
def catalog(request):
    return render(request, r'base/base_page.html')

def catalog_divanov(request):
    all_divans = Divan.objects.all()

    return render(request, 'catalog_divanov.html', context={
        "divans":all_divans
    })

def add_divan(request):
    new_divan = Divan(name="КУТОЙ")

    new_divan.save()


    return redirect('/catalog/divan/')

def catalog_kovrov(request):
    return render(request, 'catalog_kovrov.html')

def divan(request, pk=1):
    return HttpResponse(f'Диван №{pk}')