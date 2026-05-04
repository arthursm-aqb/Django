class Frete:
    def __init__(self):
        self.custo_km = 0.80
        self.cidades = [
            'Aracaju',
            'Fortaleza',
            'João Pessoa',
            'Maceio',
            'Natal',
            'Recife',
            'Salvador',
            'São Luis',
            'Teresina',
        ]
        self.distancias = {
            ('Aracaju', 'Fortaleza'): 1183,
            ('Aracaju', 'João Pessoa'): 611,
            ('Aracaju', 'Maceio'): 294,
            ('Aracaju', 'Natal'): 788,
            ('Aracaju', 'Recife'): 501,
            ('Aracaju', 'Salvador'): 356,
            ('Aracaju', 'São Luis'): 1578,
            ('Aracaju', 'Teresina'): 1142,
            ('Fortaleza', 'João Pessoa'): 688,
            ('Fortaleza', 'Maceio'): 1075,
            ('Fortaleza', 'Natal'): 537,
            ('Fortaleza', 'Recife'): 800,
            ('Fortaleza', 'Salvador'): 1389,
            ('Fortaleza', 'São Luis'): 1070,
            ('Fortaleza', 'Teresina'): 634,
            ('João Pessoa', 'Maceio'): 395,
            ('João Pessoa', 'Natal'): 185,
            ('João Pessoa', 'Recife'): 120,
            ('João Pessoa', 'Salvador'): 949,
            ('João Pessoa', 'São Luis'): 1660,
            ('João Pessoa', 'Teresina'): 1224,
            ('Maceio', 'Natal'): 572,
            ('Maceio', 'Recife'): 285,
            ('Maceio', 'Salvador'): 632,
            ('Maceio', 'São Luis'): 1672,
            ('Maceio', 'Teresina'): 1236,
            ('Natal', 'Recife'): 297,
            ('Natal', 'Salvador'): 1126,
            ('Natal', 'São Luis'): 1607,
            ('Natal', 'Teresina'): 1171,
            ('Recife', 'Salvador'): 839,
            ('Recife', 'São Luis'): 1573,
            ('Recife', 'Teresina'): 1137,
            ('Salvador', 'São Luis'): 1599,
            ('Salvador', 'Teresina'): 1163,
            ('São Luis', 'Teresina'): 446,
        }

    def listar_cidades(self):
        return self.cidades

    def buscar_distancia(self, origem, destino):
        if origem == destino:
            return 0

        distancia = self.distancias.get((origem, destino))

        if distancia is None:
            distancia = self.distancias.get((destino, origem))

        return distancia

    def calcular_frete(self, origem, destino):
        distancia = self.buscar_distancia(origem, destino)

        if distancia is None:
            return None

        valor = distancia * self.custo_km

        return {
            'origem': origem,
            'destino': destino,
            'distancia': distancia,
            'custo_km': self.custo_km,
            'valor': valor,
        }
