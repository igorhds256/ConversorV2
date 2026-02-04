from django.urls import path
from .views import comprimento

urlpatterns = [
    path('', comprimento, name='comprimento')
]