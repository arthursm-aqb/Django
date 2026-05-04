from django.shortcuts import render

from .services import site


Visualizar = site()


def index(request):
    return render(
        request,
        'questao01/index.html',
        {'postagens': Visualizar.listar_postagens()},
    )


def adicionar_comentario(request, postagem_id):
    postagens = Visualizar.listar_postagens()
    item = postagens[postagem_id - 1]

    if request.method != 'POST':
        return render(
            request,
            'questao01/comentarios.html',
            {
                'item': item,
                'mensagem': 'Envie o comentário usando o formulário.',
                'erro': True,
            },
        )

    autor = request.POST.get('autor', '').strip()
    conteudo = request.POST.get('conteudo', '').strip()

    if not autor or not conteudo:
        return render(
            request,
            'questao01/comentarios.html',
            {
                'item': item,
                'mensagem': 'Preencha autor e comentário corretamente.',
                'erro': True,
            },
        )

    Visualizar.registrar_comentario(postagem_id, autor, conteudo)

    return render(
        request,
        'questao01/comentarios.html',
        {
            'item': item,
            'mensagem': 'Comentário registrado com sucesso.',
        },
    )
