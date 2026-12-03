# ChatBot de Estrutura de Dados com Árvore Binária de Busca

Trabalho final da disciplina de **Estrutura de Dados**, com o Prof. Silvano Malfatti.
Aluno: **Eric**

É uma aplicação de linha de comando (CLI): um chatbot que responde perguntas sobre os conteúdos da disciplina. Todo o conhecimento do bot fica guardado numa **árvore binária de busca**, construída a partir do código desenvolvido em sala de aula.

## Como a árvore é usada

| Ação no chatbot | Operação na árvore |
|---|---|
| Perguntar "o que é pilha?" | **Busca** (`search`) do termo `pilha` |
| Ensinar um termo novo | **Inserção** (`insert` / `insertRecursive`, código da aula) |
| `/esquecer <termo>` | **Remoção** (`remove`): folha, um filho ou dois filhos |
| `/termos` | Percurso **em ordem**, que lista os termos em ordem alfabética |
| `/preordem` e `/posordem` | Percursos **pré-ordem** e **pós-ordem** |
| `/arvore` | Desenha a árvore no terminal |
| `/info` | Tamanho, altura, menor e maior termo |

Cada nó guarda o **termo** (`data`), que é a chave das comparações, e a **resposta** (`answer`). Os termos menores (em ordem alfabética) ficam à esquerda e os maiores à direita.

Os termos iniciais são inseridos de forma **balanceada**: primeiro o termo do meio da lista ordenada, depois o meio de cada metade, e assim por diante. Se fossem inseridos em ordem alfabética, a árvore ficaria toda pendurada para a direita, como uma lista. Com essa ordem, os 22 termos ficam em apenas 5 níveis, e qualquer busca faz no máximo 5 comparações.

## Código da aula

O arquivo `arvore_binaria.py` parte do código da aula de 05/11 (`Node`, `BinaryTree`, `insert`, `insertRecursive` e `isEmpty`), com estas correções:

- `isEmpty()` não tinha `return`;
- `current.left` e `current.right` foram trocados por `currentNode.left` e `currentNode.right`;
- `currentNode.Right`, com R maiúsculo, foi trocado por `currentNode.right`;
- a chamada recursiva da direita usava `self.insert(...)` e passou a usar `self.insertRecursive(...)`.

Também foram acrescentados `search`, `preOrder`, `inOrder`, `postOrder`, `size`, `height`, `minimum`, `maximum`, `remove` e `printTree`.

## Estrutura do projeto

```
arvore_binaria.py   # árvore binária de busca (código da aula + extensões)
chatbot.py          # aplicação CLI que usa a árvore
test_arvore.py      # testes automáticos
```

## Como executar

É preciso ter o Python 3 instalado. Não há bibliotecas externas.

```bash
python chatbot.py            # abre o chatbot
python arvore_binaria.py     # exemplo da aula (8, 3, 15)
python -m unittest -v        # roda os 17 testes
```

## Exemplo de uso

```
Você: o que é pilha?
Bot: Estrutura LIFO (último a entrar, primeiro a sair). Operações: push (empilhar) e pop (desempilhar).

Você: o que é hash?
Bot: Ainda não sei o que é "hash".
Bot: Quer me ensinar? (s/n) s
Bot: Explique o que é "hash": Tabela de espalhamento
Bot: Aprendi! "hash" foi inserido na árvore.

Você: /info
Termos cadastrados: 23
Altura da árvore:   5
Menor termo:        array
Maior termo:        variavel de referencia
```
