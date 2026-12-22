from django.shortcuts import render

# views : handle the user request and return responses 
# django view types 
# Function based views : written as python function , they are simple and ideal for the small straightforward logic such as display any list or handle any submission 

# class based views : They offers better orgnization reusability and support for object oriented features they are suitable for complex application , reusable components or features that required handling multiple https methods cleanly ... 
from django.views import View
from  django.views.generic import ListView
from django.http import HttpResponse
from .models import Dishes
class ListDishes(ListView):
    model = Dishes
    template_name = "list.html"
    context_object_name = "object_list"
    
class HomeView(View):
    def get(self,request):
        return HttpResponse("Hello Django users")
    