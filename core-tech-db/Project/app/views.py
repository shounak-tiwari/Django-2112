from django.shortcuts import render
from .models import Customer
from django.http import HttpResponse

def create_customer(request):
    if request.method =="POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        C = Customer.objects.create(name=name,email=email)
        C.save()
        return HttpResponse("Data is saved into data base")
    return render(request , 'index.html')


def read_customer(request):
    customer = Customer.objects.all()
    return render(request,'read.html',{'customer':customer})