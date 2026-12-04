from django.urls import path

from . import views

urlpatterns = [
    path('', views.home),
    path('quemsou/', views.quemsou),
]
