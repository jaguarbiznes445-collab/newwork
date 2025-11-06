from django.shortcuts import render

def index(request):
    return render(request, 'arbitrage/site.html')