from arvore_binaria import ArvoreBinariaBusca
from no import No, VERMELHO, PRETO


class ArvoreRubroNegra(ArvoreBinariaBusca):

    # ROTAÇÕES
    def rotacao_esquerda(self, no):
        filho = no.direita
        no.direita = filho.esquerda

        if filho.esquerda:
            filho.esquerda.pai = no

        filho.pai = no.pai

        if no.pai is None:
            self.raiz = filho
        elif no == no.pai.esquerda:
            no.pai.esquerda = filho
        else:
            no.pai.direita = filho

        filho.esquerda = no
        no.pai = filho

    def rotacao_direita(self, no):
        filho = no.esquerda
        no.esquerda = filho.direita

        if filho.direita:
            filho.direita.pai = no

        filho.pai = no.pai

        if no.pai is None:
            self.raiz = filho
        elif no == no.pai.direita:
            no.pai.direita = filho
        else:
            no.pai.esquerda = filho

        filho.direita = no
        no.pai = filho


    # INSERÇÃO 
    def inserir(self, valor):
        novo = No(valor)

        if self.raiz is None:
            self.raiz = novo
            self.raiz.cor = PRETO
            return

        atual = self.raiz
        pai = None

        while atual:
            pai = atual
            atual = atual.esquerda if valor < atual.valor else atual.direita

        novo.pai = pai

        if valor < pai.valor:
            pai.esquerda = novo
        else:
            pai.direita = novo

        self.ajustarInsercao(novo)

    def ajustarInsercao(self, no):
        while no != self.raiz and no.pai.cor == VERMELHO:
            pai = no.pai
            avo = pai.pai

            if pai == avo.esquerda:
                tio = avo.direita

                if tio and tio.cor == VERMELHO:
                    pai.cor = PRETO
                    tio.cor = PRETO
                    avo.cor = VERMELHO
                    no = avo
                else:
                    if no == pai.direita:
                        no = pai
                        self.rotacao_esquerda(no)

                    pai.cor = PRETO
                    avo.cor = VERMELHO
                    self.rotacao_direita(avo)
            else:
                tio = avo.esquerda

                if tio and tio.cor == VERMELHO:
                    pai.cor = PRETO
                    tio.cor = PRETO
                    avo.cor = VERMELHO
                    no = avo
                else:
                    if no == pai.esquerda:
                        no = pai
                        self.rotacao_direita(no)

                    pai.cor = PRETO
                    avo.cor = VERMELHO
                    self.rotacao_esquerda(avo)

        self.raiz.cor = PRETO

   
    # REMOÇÃO 
    def remover(self, valor):
        no = self.buscar(valor)
        if no:
            self._remover_no(no)

    def _remover_no(self, no):
        pai = no.pai
        cor_original = no.cor

        if no.esquerda is None:
            filho = no.direita
            self.transplantar(no, no.direita)

        elif no.direita is None:
            filho = no.esquerda
            self.transplantar(no, no.esquerda)

        else:
            sucessor = self.minimo(no.direita)
            cor_original = sucessor.cor
            filho = sucessor.direita
            pai = sucessor.pai

            if sucessor.pai != no:
                self.transplantar(sucessor, sucessor.direita)
                sucessor.direita = no.direita
                sucessor.direita.pai = sucessor
            else:
                pai = sucessor

            self.transplantar(no, sucessor)
            sucessor.esquerda = no.esquerda
            sucessor.esquerda.pai = sucessor
            sucessor.cor = no.cor

        if cor_original == PRETO:
            self._ajustar_remocao(filho, pai)


    def _ajustar_remocao(self, no, pai):
        while (no != self.raiz) and (no is None or no.cor == PRETO):

            # NO É FILHO ESQUERDO
            if no == pai.esquerda:
                irmao = pai.direita

                # CASO 1: IRMÃO VERMELHO
                if irmao and irmao.cor == VERMELHO:
                    irmao.cor = PRETO
                    pai.cor = VERMELHO
                    self.rotacao_esquerda(pai)
                    irmao = pai.direita

                # CASO 2: IRMÃO PRETO COM FILHOS PRETOS
                if ((irmao.esquerda is None or irmao.esquerda.cor == PRETO) and
                    (irmao.direita is None or irmao.direita.cor == PRETO)):
                    irmao.cor = VERMELHO
                    no = pai
                    pai = no.pai
                else:
                    # CASO 3: IRMÃO PRETO, FILHO DIREITO PRETO
                    if irmao.direita is None or irmao.direita.cor == PRETO:
                        if irmao.esquerda:
                            irmao.esquerda.cor = PRETO
                        irmao.cor = VERMELHO
                        self.rotacao_direita(irmao)
                        irmao = pai.direita

                    # CASO 4: IRMÃO PRETO, FILHO DIREITO VERMELHO
                    irmao.cor = pai.cor
                    pai.cor = PRETO
                    if irmao.direita:
                        irmao.direita.cor = PRETO
                    self.rotacao_esquerda(pai)
                    no = self.raiz

            # NO É FILHO DIREITO (CASOS ESPELHADOS)
            else:
                irmao = pai.esquerda

                if irmao and irmao.cor == VERMELHO:
                    irmao.cor = PRETO
                    pai.cor = VERMELHO
                    self.rotacao_direita(pai)
                    irmao = pai.esquerda

                if ((irmao.esquerda is None or irmao.esquerda.cor == PRETO) and
                    (irmao.direita is None or irmao.direita.cor == PRETO)):
                    irmao.cor = VERMELHO
                    no = pai
                    pai = no.pai
                else:
                    if irmao.esquerda is None or irmao.esquerda.cor == PRETO:
                        if irmao.direita:
                            irmao.direita.cor = PRETO
                        irmao.cor = VERMELHO
                        self.rotacao_esquerda(irmao)
                        irmao = pai.esquerda

                    irmao.cor = pai.cor
                    pai.cor = PRETO
                    if irmao.esquerda:
                        irmao.esquerda.cor = PRETO
                    self.rotacao_direita(pai)
                    no = self.raiz

        if no:
            no.cor = PRETO
