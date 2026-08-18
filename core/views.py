from django.shortcuts import render

# Create your views here.


def index(request):
    return render(request, 'home-startup.html')

def about(request):
    return render(request, 'about-me.html')

def services(request):
    return render(request, 'our-provide-service.html')

def contact(request):
    return render(request, 'contact.html')

def training(request):
    return render(request, 'training.html')

def projects(request):
    return render(request, 'projects.html')

def blog(request):
    return render(request, 'blog.html')


def service_details(request):
    return render(request, 'service-single.html')
