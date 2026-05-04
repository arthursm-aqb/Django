from dataclasses import dataclass, field


@dataclass
class Comentario:
    conteudo: str
    autor: str

    def to_dict(self):
        return {
            'autor': self.autor,
            'conteudo': self.conteudo,
        }


@dataclass
class Postagem:
    titulo: str
    conteudo: str
    comentarios: list[Comentario] = field(default_factory=list)

    def adicionar_comentario(self, comentario: Comentario):
        self.comentarios.append(comentario)


class site:
    def __init__(self):
        self._postagens = {
            1: Postagem(
                titulo ='Teoria da conspiração sobre 67',
                conteudo = '67 surgiu do nada da internet e já fez lavagem cerebral em vários jovens!'
            ),
            2: Postagem(
                titulo ='Abacatudo e moranguete',
                conteudo = 'É uma sensação no tiktok e hoje velhos estão viciados em assistir essa novela de I.A' 
            ),
        }

    def listar_postagens(self):
        return [
            {
                'id': postagem_id,
                'postagem': postagem,
            }
            for postagem_id, postagem in self._postagens.items()
        ]

    def registrar_comentario(self, postagem_id, autor, conteudo):
        postagem = self._postagens.get(postagem_id)

        if postagem is None:
            return None

        comentario = Comentario(autor=autor.strip(), conteudo=conteudo.strip())

        postagem.adicionar_comentario(comentario)
        return comentario
