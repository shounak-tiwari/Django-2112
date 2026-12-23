from django.contrib import admin
from django.urls import path
from CURD import classViews
from CURD import functionViews

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',classViews.ListDishes.as_view()),
    path('home',classViews.HomeView.as_view()),
    path('about',functionViews.Home)
]
