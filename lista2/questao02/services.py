from dataclasses import dataclass


@dataclass
class Cidade:
    nome: str
    temperatura: int
    clima: str
    vento: str


class Previsao:
    def __init__(self):
        self.cidades = {
            'fortaleza': Cidade('Fortaleza', 32, 'Ensolarado', '14 km/h'),
            'natal': Cidade('Natal', 29, 'Parcialmente nublado', '18 km/h'),
            'macaiba': Cidade('Macaíba', 30, 'Quente e seco', '10 km/h'),
            'são paulo': Cidade('São Paulo', 23, 'Nublado', '12 km/h'),
            'curitiba': Cidade('Curitiba', 18, 'Frio e chuvoso', '9 km/h'),
            'joão pessoa': Cidade('João Pessoa', 31, 'Sol com nuvens', '16 km/h'),
            'salvador': Cidade('Salvador', 30, 'Ensolarado', '20 km/h'),
            'florianopolis': Cidade('Florianopolis', 22, 'Vento moderado', '24 km/h'),
            'teresina': Cidade('Teresina', 36, 'Muito quente', '8 km/h'),
            'vitória': Cidade('Vitória', 27, 'Céu limpo', '15 km/h'),
        }

    def pegar_tempo(self, cidade):
        return self.cidades.get(cidade.lower())
