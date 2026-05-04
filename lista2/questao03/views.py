from django.shortcuts import render

from .services import Frete


frete = Frete()


def index(request):
    return render(request,'questao03/index.html', {'cidades': frete.listar_cidades()})


def calcular_frete(request):
    origem = request.GET.get('origem', '')
    destino = request.GET.get('destino', '')

    if not origem or not destino:
        return render(request,'questao03/resultado.html', {'erro': 'Selecione a cidade de origem e a cidade de destino.'})

    resultado = frete.calcular_frete(origem, destino)

    if resultado is None:
        return render(request,'questao03/resultado.html', {'erro': 'Não existe distância cadastrada para esse trajeto.'})

    return render(request, 'questao03/resultado.html', {'resultado': resultado})
