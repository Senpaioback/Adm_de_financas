import pandas as pd
import csv
from pathlib import Path
from datetime import date, datetime, timedelta

ARQUIVO = Path(__file__).resolve().parent.parent / "produtos_loja.csv"
def alterar_produto():
    id_escolhido = input("Digite o ID do produto: ")

    encontrou = False
    produtos = []

    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        campos = leitor.fieldnames

        for produto in leitor:
            if produto["id"] == id_escolhido:
                encontrou = True
                print("Produto encontrado!")
                print(produto)

                coluna = input("Qual informação deseja alterar? ")

                if coluna not in produto:
                    print("Essa coluna não existe")
                else:
                    print("Coluna encontrada!")

                    novo_valor = input("Digite a alteração: ")

                    produto[coluna] = novo_valor

                    print("Produto atualizado!")
                    print(produto)

            produtos.append(produto)

    if encontrou == False:
        print("Produto não encontrado!")
        return

    with open(ARQUIVO, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)

        escritor.writeheader()
        escritor.writerows(produtos)

    print("Alterações salvas no arquivo!")

print(alterar_produto())