from django.shortcuts import render, HttpResponse
from datetime import datetime

divans = [
    {
        'pk':0,
        'name':'Аврора',
        'price':32000
    },
        {
        'pk':1,
        'name':'Дионис',
        'price':323000
    },
        {
        'pk':2,
        'name':'МОДЕРН-3',
        'price':79000
    },
]

# Create your views here.
def catalog(request):
    return render(request, 'index.html')

def catalog_divanov(request):
    return render(request, 'catalog_divanov.html', context={
        'divans':divans,
        'time': datetime.now()
    })

def catalog_kovrov(request):
    return HttpResponse('Страница ковров')

def divan(request, pk=1):
    return HttpResponse(f'Диван №{divans[pk]}')