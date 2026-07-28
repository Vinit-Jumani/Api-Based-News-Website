from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('',views.index),
    path('sports/',views.sports,name="sports"),
    path('search',views.search,name="search"),
    path('technology', views.technology, name="technology"),
    path('politics', views.politics, name="politics"),
]