from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'index.html')
def home(request):
    return render(request,'home.html')
def portfolio(request):
    return render(request,'portfolio-details.html')
def service(request):
    return render(request,'service-details.html')
def privacy(request):
    return render(request,'privacy.html')
def terms(request):
    return render(request,'terms.html')
def starter(request):
    return render(request,'starter-page.html')