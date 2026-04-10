from django.shortcuts import render

def index(request):
    return render(request, 'maison_doree/index.html')
