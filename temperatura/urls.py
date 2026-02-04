from django.urls import path
from .views import temperatura

urlpatterns = [
    path('', temperatura, name='temperatura')
]