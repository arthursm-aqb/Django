from django.urls import path

from . import views


app_name = 'questao01'

urlpatterns = [
    path('', views.index, name='index'),
    path('postagens/<int:postagem_id>/comentarios/', views.adicionar_comentario, name='adicionar_comentario')
]
