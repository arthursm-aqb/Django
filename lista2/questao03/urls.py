from django.urls import path
from . import views


app_name = 'questao03'

urlpatterns = [
    path('', views.index, name='index'),
    path('calcular/', views.calcular_frete, name='calcular_frete'),
]
