"""
Árvore Binária de Busca (ABB)
-----------------------------
Base: código desenvolvido em sala de aula (aula de 05/11) -- classes Node e
BinaryTree com os métodos insert, insertRecursive e isEmpty.

Correções feitas no código da aula:
  - isEmpty() agora tem `return` (antes devolvia sempre None);
  - `current.left` / `current.right` -> `currentNode.left` / `currentNode.right`;
  - `currentNode.Right` -> `currentNode.right` (com R maiúsculo criava outro atributo);
  - a chamada recursiva da direita usava `self.insert(...)` -> `self.insertRecursive(...)`.

Extensões feitas para o trabalho final:
  - busca (search), percursos (pré-ordem, em ordem, pós-ordem),
    altura, tamanho, mínimo, máximo, remoção e impressão da árvore.

Regra da ABB: valores MENORES ficam à ESQUERDA, MAIORES (ou iguais) à DIREITA.
"""


class Node:
    """Nó da árvore: guarda o dado (chave), uma informação extra e os dois filhos."""

    def __init__(self, data, answer=None):
        self.data = data          # chave usada nas comparações
        self.answer = answer      # informação associada à chave (ex.: resposta do chatbot)
        self.left = None          # filho esquerdo (menores)
        self.right = None         # filho direito (maiores ou iguais)


class BinaryTree:
    def __init__(self):
        self.root = None  # Temos sempre que verificar se o root está apontando pra alguém

    # ------------------------------------------------------------------
    # CÓDIGO DA AULA (corrigido)
    # ------------------------------------------------------------------
    def isEmpty(self):
        """Retorna True se a árvore está vazia (root == None)."""
        return self.root is None

    def insert(self, data, answer=None):
        """Cria o nó que será inserido na árvore."""
        newNode = Node(data, answer)

        # verifica se a árvore está vazia e, caso sim, insere na raiz
        if self.isEmpty():
            self.root = newNode
            return

        self.insertRecursive(self.root, newNode)

    def insertRecursive(self, currentNode, newNode):
        """currentNode = nó visitado (começa pela raiz)."""
        # verifica se o novo nó é menor que o nó que estou visitando -> esquerda
        if newNode.data < currentNode.data:
            # filho do nó visitado é nulo: o novo nó é inserido nesta posição
            if currentNode.left is None:
                currentNode.left = newNode
            else:
                self.insertRecursive(currentNode.left, newNode)

        # caso contrário, o novo nó vai para a direita
        else:
            if currentNode.right is None:
                currentNode.right = newNode
            else:
                self.insertRecursive(currentNode.right, newNode)

    # ------------------------------------------------------------------
    # BUSCA
    # ------------------------------------------------------------------
    def search(self, data):
        """Retorna o nó que tem `data`, ou None se não existir."""
        return self.searchRecursive(self.root, data)

    def searchRecursive(self, currentNode, data):
        # chegou num filho vazio: o valor não está na árvore
        if currentNode is None:
            return None
        if data == currentNode.data:
            return currentNode
        # mesma regra da inserção: menor vai para a esquerda, maior para a direita
        if data < currentNode.data:
            return self.searchRecursive(currentNode.left, data)
        return self.searchRecursive(currentNode.right, data)

    # ------------------------------------------------------------------
    # PERCURSOS
    # ------------------------------------------------------------------
    def preOrder(self):
        """Raiz -> esquerda -> direita."""
        result = []
        self.preOrderRecursive(self.root, result)
        return result

    def preOrderRecursive(self, currentNode, result):
        if currentNode is not None:
            result.append(currentNode.data)
            self.preOrderRecursive(currentNode.left, result)
            self.preOrderRecursive(currentNode.right, result)

    def inOrder(self):
        """Esquerda -> raiz -> direita. Numa ABB devolve os valores em ordem crescente."""
        result = []
        self.inOrderRecursive(self.root, result)
        return result

    def inOrderRecursive(self, currentNode, result):
        if currentNode is not None:
            self.inOrderRecursive(currentNode.left, result)
            result.append(currentNode.data)
            self.inOrderRecursive(currentNode.right, result)

    def postOrder(self):
        """Esquerda -> direita -> raiz."""
        result = []
        self.postOrderRecursive(self.root, result)
        return result

    def postOrderRecursive(self, currentNode, result):
        if currentNode is not None:
            self.postOrderRecursive(currentNode.left, result)
            self.postOrderRecursive(currentNode.right, result)
            result.append(currentNode.data)

    # ------------------------------------------------------------------
    # INFORMAÇÕES DA ÁRVORE
    # ------------------------------------------------------------------
    def size(self):
        """Quantidade de nós."""
        return self.sizeRecursive(self.root)

    def sizeRecursive(self, currentNode):
        if currentNode is None:
            return 0
        return 1 + self.sizeRecursive(currentNode.left) + self.sizeRecursive(currentNode.right)

    def height(self):
        """Quantidade de níveis (árvore vazia = 0, só a raiz = 1)."""
        return self.heightRecursive(self.root)

    def heightRecursive(self, currentNode):
        if currentNode is None:
            return 0
        return 1 + max(self.heightRecursive(currentNode.left),
                       self.heightRecursive(currentNode.right))

    def minimum(self):
        """Menor valor: o nó mais à esquerda."""
        if self.isEmpty():
            return None
        currentNode = self.root
        while currentNode.left is not None:
            currentNode = currentNode.left
        return currentNode.data

    def maximum(self):
        """Maior valor: o nó mais à direita."""
        if self.isEmpty():
            return None
        currentNode = self.root
        while currentNode.right is not None:
            currentNode = currentNode.right
        return currentNode.data

    # ------------------------------------------------------------------
    # REMOÇÃO
    # ------------------------------------------------------------------
    def remove(self, data):
        """Remove o nó com `data`. Retorna True se removeu, False se não achou."""
        self.root, removed = self.removeRecursive(self.root, data)
        return removed

    def removeRecursive(self, currentNode, data):
        """
        Devolve (nova raiz desta subárvore, removeu?).

        Casos tratados:
          1) Nó não encontrado (chegou em None).
          2) Nó é folha (sem filhos) -> simplesmente sai da árvore.
          3) Nó tem um filho só -> o filho ocupa o lugar dele.
          4) Nó tem dois filhos -> é substituído pelo SUCESSOR
             (menor valor da subárvore direita), que depois é removido de lá.
        """
        # Caso 1
        if currentNode is None:
            return None, False

        if data < currentNode.data:
            currentNode.left, removed = self.removeRecursive(currentNode.left, data)
            return currentNode, removed

        if data > currentNode.data:
            currentNode.right, removed = self.removeRecursive(currentNode.right, data)
            return currentNode, removed

        # Achou o nó. Casos 2 e 3: zero ou um filho
        if currentNode.left is None:
            return currentNode.right, True
        if currentNode.right is None:
            return currentNode.left, True

        # Caso 4: dois filhos -> copia o sucessor e remove o sucessor da direita
        successor = currentNode.right
        while successor.left is not None:
            successor = successor.left
        currentNode.data = successor.data
        currentNode.answer = successor.answer
        currentNode.right, _ = self.removeRecursive(currentNode.right, successor.data)
        return currentNode, True

    # ------------------------------------------------------------------
    # VISUALIZAÇÃO
    # ------------------------------------------------------------------
    def printTree(self):
        """Desenha a árvore deitada: a raiz fica à esquerda e a direita fica em cima."""
        if self.isEmpty():
            print("(árvore vazia)")
            return
        self.printRecursive(self.root, 0)

    def printRecursive(self, currentNode, level):
        if currentNode is not None:
            self.printRecursive(currentNode.right, level + 1)
            print("        " * level + "-> " + str(currentNode.data))
            self.printRecursive(currentNode.left, level + 1)


if __name__ == "__main__":
    # Exemplo da aula: 8, 3 e 15
    tree = BinaryTree()
    tree.insert(8)
    tree.insert(3)
    tree.insert(15)

    print(tree.root.data)        # 8
    print(tree.root.left.data)   # 3
    print(tree.root.right.data)  # 15
