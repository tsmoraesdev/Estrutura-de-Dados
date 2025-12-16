from arvore_rubro_negra import ArvoreRubroNegra

arvore = ArvoreRubroNegra()

valores = [2, 5, 8, 9, 10]

for v in valores:
    print(f"\nInserindo {v}")
    arvore.inserir(v)
    arvore.imprimir()

print("\nRemovendo 8")
arvore.remover(8)
arvore.imprimir()
