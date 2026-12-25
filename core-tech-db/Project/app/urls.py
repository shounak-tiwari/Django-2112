from django.urls import path
from .views import create_customer,read_customer

urlpatterns = [
    path('register/',create_customer),
    path('read/',read_customer),
]
