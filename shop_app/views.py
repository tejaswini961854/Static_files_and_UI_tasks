from django.shortcuts import render
from .models import Coffee

def home(request):
    menu = Coffee.objects.all()
    return render(request, 'shop_app/home.html', {'menu': menu})
