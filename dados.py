"""Trabalho de reposição: leitura e escrita dos arquivos da lista de filmes."""

import csv
from pathlib import Path

# Pasta onde este arquivo .py está. Assim o programa encontra os arquivos
# mesmo quando é executado a partir de outra pasta.
PASTA = Path(__file__).parent
CAMINHO_FILMES = PASTA / "filmes.csv"
CAMINHO_LISTA = PASTA / "assistir.csv"
CAMINHO_TESTE = PASTA / "teste_lista.csv"  # usado só no teste

CAMPOS_LISTA = ["titulo", "ano", "genero", "duracao", "status", "nota_pessoal"]


def carregar_filmes():
    """Lê o filmes.csv e devolve uma lista de dicionários, com ano, duração e nota em número."""
    filmes = []
    with open(CAMINHO_FILMES, encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            filme = {
                "titulo": linha["titulo"],
                "ano": int(linha["ano"]),
                "genero": linha["genero"],
                "duracao": int(linha["duracao"]),
                "nota": float(linha["nota"]),
            }
            filmes.append(filme)
    return filmes


def carregar_lista(caminho=CAMINHO_LISTA):
    """Lê o arquivo da lista e devolve um dicionário: {titulo: dados do filme}.

    Se o arquivo ainda não existe, devolve um dicionário vazio.
    """
    lista = {}
    try:
        with open(caminho, encoding="utf-8", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                lista[linha["titulo"]] = {
                    "ano": int(linha["ano"]),
                    "genero": linha["genero"],
                    "duracao": int(linha["duracao"]),
                    "status": linha["status"],
                    "nota_pessoal": linha["nota_pessoal"],
                }
    except FileNotFoundError:
        # Ninguém adicionou filmes ainda: não é um erro, só não há nada.
        pass
    return lista


def gravar_lista(lista, caminho=CAMINHO_LISTA):
    """ITEM 1: reescreve o arquivo da lista inteiro com os filmes do dicionário (modo "w").

    Escreve o cabeçalho (CAMPOS_LISTA) e depois uma linha por filme.
    O título é a chave do dicionário, por isso use .items().
    """
    # TODO: implemente esta função
    pass


def editar_filme(lista, titulo, status, nota_pessoal):
    """ITEM 2: devolve uma CÓPIA do filme com o status e a nota pessoal novos.

    A lista original não muda: quem chama decide se guarda a cópia ou não.
    """
    # TODO: implemente esta função
    pass


if __name__ == "__main__":
    exemplo = {
        "Matrix": {"ano": 1999, "genero": "Ficção científica", "duracao": 136,
                   "status": "Assistido", "nota_pessoal": "9"},
        "Toy Story": {"ano": 1995, "genero": "Animação", "duracao": 81,
                      "status": "Quero ver", "nota_pessoal": ""},
    }

    novo = editar_filme(exemplo, "Toy Story", "Assistido", "10")
    print("Cópia editada:", novo["status"], novo["nota_pessoal"])  # Assistido 10
    print("Original:", exemplo["Toy Story"]["status"])  # Quero ver

    # Grava a lista de exemplo num arquivo de teste (não mexe no assistir.csv) e lê de volta.
    gravar_lista(exemplo, CAMINHO_TESTE)
    lido = carregar_lista(CAMINHO_TESTE)
    print("Gravados e lidos de volta:", len(lido))  # 2
    print("Matrix lido:", lido["Matrix"])
