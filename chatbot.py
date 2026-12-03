"""
ChatBot de Estrutura de Dados - aplicação CLI com Árvore Binária de Busca
--------------------------------------------------------------------------
O "cérebro" do chatbot é uma Árvore Binária de Busca (arvore_binaria.py):
  - cada TERMO (ex.: "pilha") é a chave de um nó;
  - a RESPOSTA sobre o termo fica guardada no próprio nó;
  - perguntar algo = BUSCAR o termo na árvore;
  - ensinar algo novo = INSERIR um nó;
  - esquecer = REMOVER um nó;
  - listar termos em ordem alfabética = percurso EM ORDEM.

Execute com:  python chatbot.py
"""

import unicodedata

from arvore_binaria import BinaryTree


# Base de conhecimento inicial: conteúdos vistos na disciplina
BASE_INICIAL = {
    "estrutura de dados": "Mecanismos para organizar dados na memória, facilitando a busca e o acesso.",
    "variavel de referencia": "Variável que guarda o ENDEREÇO de um dado na memória, e não o dado em si.",
    "init": "__init__ é o inicializador da classe: roda quando o objeto é criado e define os atributos iniciais.",
    "self": "Representa o próprio objeto; é uma variável de referência para o endereço dele na memória.",
    "array": "Coleção de dados do mesmo tipo, em posições acessadas por índice.",
    "arraylist": "Lista sobre um array que cresce sozinha: quando enche, cria um array com o dobro do tamanho e copia os elementos.",
    "pilha": "Estrutura LIFO (último a entrar, primeiro a sair). Operações: push (empilhar) e pop (desempilhar).",
    "fila": "Estrutura FIFO (primeiro a entrar, primeiro a sair). Operações: enqueue (entrar) e dequeue (sair).",
    "heranca": "Conceito de POO em que uma classe aproveita o que outra já tem. Ex.: Stack(ArrayList) e Queue(ArrayList).",
    "lista encadeada": "Sequência de nós em que cada nó guarda o dado e a referência para o próximo (next).",
    "tail": "Referência para o último nó da lista encadeada; permite inserir no fim sem percorrer a lista.",
    "cli": "Interface de Linha de Comando: o usuário controla o programa digitando comandos no terminal.",
    "arvore": "Estrutura não linear e hierárquica formada por nós ligados por arestas, sem ciclos. Começa pela raiz.",
    "arvore binaria de busca": "Árvore em que cada nó tem até 2 filhos: menores à esquerda, maiores à direita.",
    "raiz": "Primeiro nó da árvore, no topo da hierarquia.",
    "folha": "Nó que não tem filhos.",
    "grafo": "Conjunto de vértices ligados por arestas, usado para modelar relações. Pode ter ciclos.",
    "pre ordem": "Percurso que visita a raiz, depois a subárvore esquerda e depois a direita.",
    "em ordem": "Percurso que visita a esquerda, depois a raiz e depois a direita. Na ABB devolve os valores ordenados.",
    "pos ordem": "Percurso que visita a esquerda, depois a direita e, por último, a raiz.",
    "recursao": "Quando uma função chama a si mesma, resolvendo um pedaço menor do problema a cada chamada.",
    "arvore balanceada": "Árvore em que os dois lados de cada nó têm alturas parecidas, o que mantém a busca rápida.",
}

# Começos de frase que o bot ignora para descobrir qual é o termo perguntado
PREFIXOS = [
    "o que significa", "o que sao", "o que e", "oque e", "oq e", "o que eh",
    "me explica", "me explique", "explique", "explica", "defina",
    "me fala sobre", "fale sobre", "me fale sobre", "quem e",
]
ARTIGOS = ["o ", "a ", "os ", "as ", "um ", "uma "]

AJUDA = """
Comandos disponíveis:
  (qualquer pergunta)    -> ex.: "o que é pilha?"
  /termos                -> lista os termos em ordem alfabética (percurso EM ORDEM)
  /preordem              -> mostra os termos em pré-ordem
  /posordem              -> mostra os termos em pós-ordem
  /arvore                -> desenha a árvore
  /info                  -> quantidade de termos, altura, menor e maior termo
  /ensinar <termo>       -> ensina um termo novo ao bot
  /esquecer <termo>      -> remove um termo da árvore
  /ajuda                 -> mostra estes comandos
  /sair                  -> encerra o chat
"""


def normalizar(texto):
    """Deixa o texto minúsculo, sem acentos, sem pontuação e sem espaços repetidos."""
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    texto = "".join(c if c.isalnum() or c == " " else " " for c in texto)
    return " ".join(texto.split())


def extrair_termo(pergunta):
    """Tira da pergunta os prefixos ("o que é") e artigos, sobrando só o termo."""
    termo = normalizar(pergunta)
    for prefixo in PREFIXOS:
        if termo.startswith(prefixo + " "):
            termo = termo[len(prefixo):].strip()
            break
    for artigo in ARTIGOS:
        if termo.startswith(artigo):
            termo = termo[len(artigo):].strip()
            break
    return termo


class ChatBot:
    def __init__(self, base=None):
        self.conhecimento = BinaryTree()
        self.carregar_balanceado(base if base is not None else BASE_INICIAL)

    def carregar_balanceado(self, base):
        """
        Insere os termos começando pelo do MEIO da lista ordenada, depois o meio
        de cada metade, e assim por diante. Se inseríssemos em ordem alfabética,
        a árvore viraria uma "lista" torta para a direita; assim ela fica balanceada.
        """
        itens = sorted((normalizar(termo), resposta) for termo, resposta in base.items())
        self.inserir_meio(itens, 0, len(itens) - 1)

    def inserir_meio(self, itens, inicio, fim):
        if inicio > fim:
            return
        meio = (inicio + fim) // 2
        termo, resposta = itens[meio]
        self.conhecimento.insert(termo, resposta)
        self.inserir_meio(itens, inicio, meio - 1)
        self.inserir_meio(itens, meio + 1, fim)

    # --------------------------------------------------------------
    # Operações do chatbot (todas usam a árvore)
    # --------------------------------------------------------------
    def responder(self, pergunta):
        """Busca o termo na árvore. Devolve a resposta ou None se não souber."""
        termo = extrair_termo(pergunta)
        no = self.conhecimento.search(termo)
        if no is None:
            return None
        return no.answer

    def ensinar(self, termo, resposta):
        """Insere um termo novo. Se ele já existir, só atualiza a resposta."""
        termo = normalizar(termo)
        no = self.conhecimento.search(termo)
        if no is not None:
            no.answer = resposta
            return False
        self.conhecimento.insert(termo, resposta)
        return True

    def esquecer(self, termo):
        return self.conhecimento.remove(normalizar(termo))

    # --------------------------------------------------------------
    # Loop da aplicação (CLI)
    # --------------------------------------------------------------
    def executar(self):
        print("=" * 60)
        print("  ChatBot de Estrutura de Dados (Árvore Binária de Busca)")
        print("=" * 60)
        print("Pergunte sobre algum conteúdo da disciplina. Ex.: o que é fila?")
        print(AJUDA)

        while True:
            try:
                entrada = input("Você: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nBot: Até mais!")
                break

            if not entrada:
                continue

            if entrada.startswith("/"):
                if not self.executar_comando(entrada):
                    break
                continue

            resposta = self.responder(entrada)
            if resposta is not None:
                print(f"Bot: {resposta}\n")
            else:
                termo = extrair_termo(entrada)
                print(f"Bot: Ainda não sei o que é \"{termo}\".")
                if input("Bot: Quer me ensinar? (s/n) ").strip().lower() == "s":
                    self.perguntar_e_ensinar(termo)
                else:
                    print()

    def perguntar_e_ensinar(self, termo):
        resposta = input(f"Bot: Explique o que é \"{termo}\": ").strip()
        if not resposta:
            print("Bot: Explicação vazia, não aprendi nada.\n")
            return
        if self.ensinar(termo, resposta):
            print(f"Bot: Aprendi! \"{termo}\" foi inserido na árvore.\n")
        else:
            print(f"Bot: Atualizei a explicação de \"{termo}\".\n")

    def executar_comando(self, entrada):
        """Executa um comando /... Retorna False quando é para sair."""
        partes = entrada.split(maxsplit=1)
        comando = partes[0].lower()
        argumento = partes[1] if len(partes) > 1 else ""
        arvore = self.conhecimento

        if comando == "/sair":
            print("Bot: Até mais!")
            return False

        elif comando == "/ajuda":
            print(AJUDA)

        elif comando == "/termos":
            print("Termos (em ordem):", ", ".join(arvore.inOrder()) or "(nenhum)", "\n")

        elif comando == "/preordem":
            print("Pré-ordem:", ", ".join(arvore.preOrder()) or "(nenhum)", "\n")

        elif comando == "/posordem":
            print("Pós-ordem:", ", ".join(arvore.postOrder()) or "(nenhum)", "\n")

        elif comando == "/arvore":
            arvore.printTree()
            print()

        elif comando == "/info":
            print(f"Termos cadastrados: {arvore.size()}")
            print(f"Altura da árvore:   {arvore.height()}")
            print(f"Menor termo:        {arvore.minimum()}")
            print(f"Maior termo:        {arvore.maximum()}\n")

        elif comando == "/ensinar":
            if not argumento:
                print("Use: /ensinar <termo>\n")
            else:
                self.perguntar_e_ensinar(normalizar(argumento))

        elif comando == "/esquecer":
            if not argumento:
                print("Use: /esquecer <termo>\n")
            elif self.esquecer(argumento):
                print(f"Bot: Esqueci \"{normalizar(argumento)}\" (nó removido da árvore).\n")
            else:
                print(f"Bot: Não encontrei \"{normalizar(argumento)}\".\n")

        else:
            print("Comando não reconhecido. Digite /ajuda.\n")

        return True


if __name__ == "__main__":
    ChatBot().executar()
