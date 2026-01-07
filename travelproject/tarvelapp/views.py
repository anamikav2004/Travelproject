from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Place
from .models import Teams
# Create your views here.
def index(request):
    obj=Place.objects.all()
    obj1=Teams.objects.all()
    return render(request,"index.html",{'result':obj,'results':obj1})

