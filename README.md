# Trabalho de Reposição (M3): Minha Lista de Filmes

Um app para montar uma lista de filmes para assistir.

## Arquivos

```text
filmes.csv      catálogo com 28 filmes (não precisa alterar)
app.py          menu do terminal, já PRONTO (não precisa alterar)
dados.py        arquivos e dicionários (itens 1 e 2)
consultas.py    list comprehension, sets, tuplas e lambda (itens 3 a 5)
```

As funções que você vai implementar têm nome e docstring, e o corpo é só `pass`
(procure por `# TODO`). **Seu trabalho é trocar cada `pass` pelo código.**

## Como rodar

Só precisa do Python, sem instalar nada. Dentro desta pasta:

```powershell
python dados.py       # teste dos itens 1 e 2
python consultas.py   # teste dos itens 3 a 5
python app.py         # o app completo
```

## Os dados

Cada linha do `filmes.csv` vira um dicionário (a leitura já está pronta em `carregar_filmes()`):

```python
{"titulo": "Cidade de Deus", "ano": 2002, "genero": "Drama", "duracao": 130, "nota": 8.6}
```

A **lista para assistir** fica no arquivo `assistir.csv` e, na memória, é um **dicionário** com o título como chave:

```python
{"Matrix": {"ano": 1999, "genero": "Ficção científica", "duracao": 136,
            "status": "Quero ver", "nota_pessoal": ""}}
```

`status` são: `"Quero ver"` ou `"Assistido"`.

## O que implementar

| # | Função | O que faz | Use |
|---|---|---|---|
| 1 | `gravar_lista(lista)` em `dados.py` | reescreve o `assistir.csv` inteiro | modo `"w"`, `DictWriter`, `.items()` |
| 2 | `editar_filme(lista, titulo, status, nota_pessoal)` em `dados.py` | devolve uma **cópia** do filme com status e nota novos | `.copy()`, `.update()` |
| 3 | `filtrar_por_anos(filmes, inicio, fim)` em `consultas.py` | filmes com ano entre `inicio` e `fim` | list comprehension |
| 4 | `relatorio_generos(filmes, lista)` em `consultas.py` | devolve 3 sets: `na_lista`, `em_comum`, `faltam` | sets (`\|`, `&`, `-`) e tupla |
| 5 | `ordenar_filmes(filmes, criterio)` em `consultas.py` | lista ordenada pelo critério escolhido | `sorted`, `key=lambda` |

Leia a docstring de cada função: ela explica o que a função recebe e o que deve devolver.

## Valores para conferir

`python consultas.py` deve mostrar:

```text
Filmes dos anos 90: 5
Título: A Chegada
Maior nota: O Poderoso Chefão
Menor duração: Toy Story
Mais recente: Parasita
Na lista: ['Animação', 'Ficção científica', 'Suspense']
Em comum: ['Ficção científica']
Faltam: ['Ação', 'Comédia', 'Drama', 'Romance', 'Terror']
```

`python dados.py` deve mostrar `Cópia editada: Assistido 10`, `Original: Quero ver` e
`Gravados e lidos de volta: 2`.

No app: adicione um filme (opção 3), edite esse filme (opção 5), saia e abra de novo. A alteração deve continuar lá (opção 4).