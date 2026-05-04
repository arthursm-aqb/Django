from django.shortcuts import render

from .services import Previsao


previsao = Previsao()


def index(request):
    return render(request, 'questao02/index.html')


def exibir_tempo(request):
    cidade_digitada = request.GET.get('cidade', '').strip()

    if not cidade_digitada:
        return render(request, 'questao02/previsao.html', {'erro': 'Digite o nome de uma cidade.'})

    cidade = previsao.pegar_tempo(cidade_digitada)

    if cidade is None:
        return render(request,'questao02/previsao.html', {'erro': 'Cidade não encontrada.'})

    return render(request,'questao02/previsao.html', {'cidade': cidade})
