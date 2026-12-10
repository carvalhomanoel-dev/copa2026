from django.shortcuts import render

def index(request):
    return render(request,"copa26/index.html")

def brasil(request):
    return render(request,"copa26/brasil.html")

def marrocos(request):
    return render(request,"copa26/marrocos.html")

