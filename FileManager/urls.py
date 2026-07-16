from django.urls import path

from FileManager import views

urlpatterns = [
    path("", views.home, name="home"),
]