"""Trabalho de reposição: consultas no catálogo com list comprehension, sets, tuplas e lambda."""

import dados

CRITERIOS = ["Título", "Maior nota", "Menor duração", "Mais recente"]


def generos_da_lista(lista, status):
    """Devolve o set de gêneros dos filmes da lista que têm o status pedido."""
    generos = set()
    for filme in lista.values():
        if filme["status"] == status:
            generos.add(filme["genero"])
    return generos


def filtrar_por_anos(filmes, inicio, fim):
    """ITEM 3: devolve apenas os filmes lançados entre inicio e fim (incluindo os dois)."""
    # TODO: implemente esta função
    pass


def relatorio_generos(filmes, lista):
    """ITEM 4: devolve três sets (uma tupla): gêneros na lista, gêneros em comum e gêneros que faltam.

    - na_lista: gêneros dos filmes assistidos OU dos que quero ver (|)
    - em_comum: gêneros que aparecem nos assistidos E nos que quero ver (&)
    - faltam: gêneros do catálogo que ainda não estão na lista (-)
    Use a função generos_da_lista para montar os sets de "Assistido" e de "Quero ver".
    """
    # TODO: implemente esta função
    pass


def ordenar_filmes(filmes, criterio):
    """ITEM 5: devolve uma lista nova com os filmes ordenados pelo critério escolhido.

    Critérios (veja CRITERIOS): "Título" (A-Z), "Maior nota" e "Mais recente"
    (maior primeiro, com reverse=True) e "Menor duração". Outro texto: devolve os filmes originais inalterados.
    """
    # TODO: implemente esta função
    pass


if __name__ == "__main__":
    filmes = dados.carregar_filmes()

    anos_90 = filtrar_por_anos(filmes, 1990, 1999)
    print("Filmes dos anos 90:", len(anos_90))  # 5

    for criterio in CRITERIOS:
        primeiro = ordenar_filmes(filmes, criterio)[0]
        print(f"{criterio}: {primeiro['titulo']}")

    exemplo = {
        "Matrix": {"ano": 1999, "genero": "Ficção científica", "duracao": 136,
                   "status": "Assistido", "nota_pessoal": "9"},
        "Toy Story": {"ano": 1995, "genero": "Animação", "duracao": 81,
                      "status": "Assistido", "nota_pessoal": "10"},
        "Interestelar": {"ano": 2014, "genero": "Ficção científica", "duracao": 169,
                         "status": "Quero ver", "nota_pessoal": ""},
        "Parasita": {"ano": 2019, "genero": "Suspense", "duracao": 132,
                     "status": "Quero ver", "nota_pessoal": ""},
    }
    na_lista, em_comum, faltam = relatorio_generos(filmes, exemplo)
    print("Na lista:", sorted(na_lista))  # Animação, Ficção científica, Suspense
    print("Em comum:", sorted(em_comum))  # Ficção científica
    print("Faltam:", sorted(faltam))  # 5 gêneros
