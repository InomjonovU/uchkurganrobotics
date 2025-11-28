from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def projetcs(request):
    return render(request, 'projects.html')

def contact(requset):
    return render(requset, 'contact.html')

def ai(request):
    return render(request, "ai.html")

def climascence(request):
    return render(request, "climascence.html")\

def agrotech(request):
    return render(request, "agrotech.html")