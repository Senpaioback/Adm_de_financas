import pandas as pd
from pathlib import Path

ARQUIVO = Path(__file__).resolve().parent.parent / "produtos_loja.csv"

# opção do menu -> (rótulo, nome da coluna no CSV)
# Ajuste os nomes das colunas para os do seu arquivo
CAMPOS = {
    "2": ("Preço", "preco_unitario"),
    "3": ("Data de entrada", "data_entrada"),
    "4": ("Quantidade em estoque", "estoque"),
    "5": ("Data da venda", "data_saida"),
}


def buscar_produto(arquivo, id_buscado):
    # dtype=str preserva zeros à esquerda (ex: "001")
    df = pd.read_csv(arquivo, sep=",", dtype=str, encoding="utf-8-sig")
    if "id" not in df.columns:
        raise ValueError("O CSV precisa ter uma coluna chamada 'id'.")
    resultado = df[df["id"] == id_buscado]

    if resultado.empty:
        return None
    return resultado.iloc[0].to_dict()


def menu():
    while True:
        print("\n---- SEJA BEM-VINDO ----")
        print("1. Consultar Produto")
        print("2. Preço do Produto")
        print("3. Quando entrou")
        print("4. Quantidade em Estoque")
        print("5. Quando Vendido")
        print("0. Sair")
        opcao = input("Opção: ").strip()

        if opcao == "0":
            break

        if opcao != "1" and opcao not in CAMPOS:
            print("Opção inválida.")
            continue

        id_produto = input("O ID do produto: ").strip()

        try:
            produto = buscar_produto(ARQUIVO, id_produto)
        except FileNotFoundError:
            print(f"Arquivo '{ARQUIVO.name}' não encontrado em '{ARQUIVO.parent}'.")
            break
        except (pd.errors.ParserError, UnicodeDecodeError, ValueError) as erro:
            print(f"Não foi possível ler o arquivo '{ARQUIVO.name}': {erro}")
            break

        if produto is None:
            print("Produto não encontrado.")
        elif opcao == "1":
            print(f"Produto encontrado: {produto}")
        else:
            rotulo, coluna = CAMPOS[opcao]
            valor = produto.get(coluna)
            if pd.isna(valor):
                valor = "sem informação"
            print(f"{rotulo}: {valor}")


if __name__ == "__main__":
    menu()
