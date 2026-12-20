from django.shortcuts import render
from .models import FigureSkater

def skaters_list(request):
    skaters = FigureSkater.objects.all()
    return render(request, 'main/skaters.html', {'skaters': skaters})
