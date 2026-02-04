from django.urls import path
from .views import massa

urlpatterns = [
    path('', massa, name='massa')
]