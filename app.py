"""Trabalho de reposição: "Minha Lista de Filmes", um app de terminal.

Este arquivo já vem PRONTO. Implemente os itens em dados.py e consultas.py
e rode com: python app.py
"""

import consultas
import dados

STATUS = ["Quero ver", "Assistido"]


def ler_numero(mensagem):
    """Pede um número inteiro ao usuário. Devolve -1 se ele digitar algo que não é número."""
    try:
        return int(input(mensagem))
    except ValueError:
        return -1


def escolher(opcoes, mensagem):
    """Mostra as opções numeradas e devolve a escolhida, ou None se o número for inválido."""
    for i in range(len(opcoes)):
        print(f"  {i + 1}. {opcoes[i]}")
    numero = ler_numero(mensagem)
    if numero < 1 or numero > len(opcoes):
        print("Opção inválida.")
        return None
    return opcoes[numero - 1]


def mostrar_filmes(filmes):
    """Imprime os filmes do catálogo, um por linha."""
    for filme in filmes:
        print(f"  {filme['titulo']} ({filme['ano']}) | {filme['genero']} | nota {filme['nota']}")
    print(f"  {len(filmes)} filmes")


def mostrar_lista(lista):
    """Imprime os filmes da lista para assistir."""
    if len(lista) == 0:
        print("  Sua lista está vazia. Use a opção 3 para adicionar filmes.")
    for titulo, filme in lista.items():
        print(f"  {titulo} | {filme['genero']} | {filme['status']} | nota '{filme['nota_pessoal']}'")


def opcao_adicionar(filmes):
    """3. Adiciona um filme do catálogo na lista e grava o arquivo (item 1)."""
    lista = dados.carregar_lista()
    titulos = [filme["titulo"] for filme in filmes]
    titulo = escolher(titulos, "Número do filme: ")
    if titulo is None:
        return
    for filme in filmes:
        if filme["titulo"] == titulo:
            lista[titulo] = {
                "ano": filme["ano"],
                "genero": filme["genero"],
                "duracao": filme["duracao"],
                "status": "Quero ver",
                "nota_pessoal": "",
            }
    dados.gravar_lista(lista)
    print(f"{titulo} está na sua lista.")


def opcao_editar():
    """5. Muda o status e a nota pessoal (item 2), mostrando antes de gravar (item 1)."""
    lista = dados.carregar_lista()
    if len(lista) == 0:
        print("Sua lista está vazia.")
        return
    titulo = escolher(sorted(lista.keys()), "Número do filme: ")
    if titulo is None:
        return
    status = escolher(STATUS, "Novo status: ")
    if status is None:
        return
    nota = ""
    if status == "Assistido":
        nota = input("Sua nota (0 a 10): ")

    novo = dados.editar_filme(lista, titulo, status, nota)
    print(f"Antes:  {lista[titulo]['status']} | nota '{lista[titulo]['nota_pessoal']}'")
    print(f"Depois: {novo['status']} | nota '{novo['nota_pessoal']}'")
    if input("Salvar? (s/n): ") == "s":
        lista[titulo] = novo
        dados.gravar_lista(lista)
        print("Salvo.")


def opcao_generos(filmes):
    """6. Mostra o relatório de gêneros da lista (item 4)."""
    na_lista, em_comum, faltam = consultas.relatorio_generos(filmes, dados.carregar_lista())
    print(f"  Gêneros na sua lista: {sorted(na_lista)}")
    print(f"  Gêneros que você já viu e ainda quer ver mais: {sorted(em_comum)}")
    print(f"  Gêneros que ainda não estão na lista: {sorted(faltam)}")


def main():
    filmes = dados.carregar_filmes()
    while True:
        print()
        print("===== Minha Lista de Filmes =====")
        print("1. Ver catálogo ordenado")
        print("2. Filtrar por faixa de anos")
        print("3. Adicionar filme à lista")
        print("4. Ver minha lista")
        print("5. Editar filme da lista")
        print("6. Relatório de gêneros")
        print("0. Sair")
        opcao = input("Escolha: ")
        print()
        if opcao == "1":
            criterio = escolher(consultas.CRITERIOS, "Ordenar por: ")
            if criterio is not None:
                mostrar_filmes(consultas.ordenar_filmes(filmes, criterio))
        elif opcao == "2":
            inicio = ler_numero("Do ano: ")
            fim = ler_numero("Até o ano: ")
            mostrar_filmes(consultas.filtrar_por_anos(filmes, inicio, fim))
        elif opcao == "3":
            opcao_adicionar(filmes)
        elif opcao == "4":
            mostrar_lista(dados.carregar_lista())
        elif opcao == "5":
            opcao_editar()
        elif opcao == "6":
            opcao_generos(filmes)
        elif opcao == "0":
            print("Até a próxima!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
