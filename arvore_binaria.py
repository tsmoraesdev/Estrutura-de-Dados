from no import No


class ArvoreBinariaBusca:
    def __init__(self):
        self.raiz = None

    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, no, valor):
        if no is None or no.valor == valor:
            return no
        if valor < no.valor:
            return self._buscar(no.esquerda, valor)
        return self._buscar(no.direita, valor)

    def minimo(self, no):
        while no.esquerda:
            no = no.esquerda
        return no

    def transplantar(self, u, v):
        if u.pai is None:
            self.raiz = v
        elif u == u.pai.esquerda:
            u.pai.esquerda = v
        else:
            u.pai.direita = v
        if v:
            v.pai = u.pai

    def imprimir(self, no=None, nivel=0, lado="raiz"):
        if no is None and nivel == 0:
            no = self.raiz
        if no is None:
            return

        print("   " * nivel + f"[{lado}] {no.valor} ({no.cor})")
        self.imprimir(no.esquerda, nivel + 1, "E")
        self.imprimir(no.direita, nivel + 1, "D")

