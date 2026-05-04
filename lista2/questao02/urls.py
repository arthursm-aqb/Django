from django.urls import path
from . import views


app_name = 'questao02'

urlpatterns = [
    path('', views.index, name='index'),
    path('previsao/', views.exibir_tempo, name='exibir_tempo')
]
