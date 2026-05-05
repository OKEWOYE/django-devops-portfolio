from django.shortcuts import render

def home(request):
    return render(request, 'mideapp/index.html')