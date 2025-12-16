VERMELHO = "vermelho"
PRETO = "preto"


class No:
    def __init__(self, valor):
        self.valor = valor
        self.cor = VERMELHO  # todo nó nasce vermelho
        self.pai = None
        self.esquerda = None
        self.direita = None
