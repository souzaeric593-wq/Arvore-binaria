"""Testes automáticos. Execute com:  python -m unittest -v"""

import unittest

from arvore_binaria import BinaryTree
from chatbot import ChatBot, extrair_termo, normalizar


def arvore_com(*valores):
    tree = BinaryTree()
    for valor in valores:
        tree.insert(valor)
    return tree


class TestBinaryTree(unittest.TestCase):
    def test_exemplo_da_aula(self):
        tree = arvore_com(8, 3, 15)
        self.assertEqual(tree.root.data, 8)
        self.assertEqual(tree.root.left.data, 3)
        self.assertEqual(tree.root.right.data, 15)

    def test_arvore_vazia(self):
        tree = BinaryTree()
        self.assertTrue(tree.isEmpty())
        self.assertEqual(tree.size(), 0)
        self.assertEqual(tree.height(), 0)
        self.assertIsNone(tree.search(1))
        self.assertFalse(tree.remove(1))

    def test_busca(self):
        tree = arvore_com(8, 3, 15, 1, 6, 20)
        self.assertEqual(tree.search(6).data, 6)
        self.assertIsNone(tree.search(7))

    def test_percursos(self):
        tree = arvore_com(8, 3, 10, 1, 6, 14)
        self.assertEqual(tree.preOrder(), [8, 3, 1, 6, 10, 14])
        self.assertEqual(tree.inOrder(), [1, 3, 6, 8, 10, 14])
        self.assertEqual(tree.postOrder(), [1, 6, 3, 14, 10, 8])

    def test_tamanho_altura_min_max(self):
        tree = arvore_com(8, 3, 10, 1, 6, 14, 13)
        self.assertEqual(tree.size(), 7)
        self.assertEqual(tree.height(), 4)
        self.assertEqual(tree.minimum(), 1)
        self.assertEqual(tree.maximum(), 14)

    def test_remover_folha(self):
        tree = arvore_com(8, 3, 10, 1)
        self.assertTrue(tree.remove(1))
        self.assertEqual(tree.inOrder(), [3, 8, 10])

    def test_remover_no_com_um_filho(self):
        tree = arvore_com(8, 3, 10, 14)
        self.assertTrue(tree.remove(10))
        self.assertEqual(tree.root.right.data, 14)

    def test_remover_no_com_dois_filhos(self):
        tree = arvore_com(8, 3, 10, 1, 6, 9, 14)
        self.assertTrue(tree.remove(8))
        self.assertEqual(tree.root.data, 9)  # sucessor
        self.assertEqual(tree.inOrder(), [1, 3, 6, 9, 10, 14])

    def test_remover_unico_no(self):
        tree = arvore_com(5)
        self.assertTrue(tree.remove(5))
        self.assertTrue(tree.isEmpty())

    def test_texto(self):
        tree = arvore_com("pilha", "fila", "arvore")
        self.assertEqual(tree.inOrder(), ["arvore", "fila", "pilha"])


class TestChatBot(unittest.TestCase):
    def setUp(self):
        self.bot = ChatBot()

    def test_normalizar(self):
        self.assertEqual(normalizar("  Árvore   Binária? "), "arvore binaria")

    def test_extrair_termo(self):
        self.assertEqual(extrair_termo("O que é uma pilha?"), "pilha")
        self.assertEqual(extrair_termo("me explica a recursão"), "recursao")
        self.assertEqual(extrair_termo("fila"), "fila")

    def test_responde_termo_conhecido(self):
        self.assertIn("LIFO", self.bot.responder("o que é pilha?"))

    def test_nao_sabe_termo_desconhecido(self):
        self.assertIsNone(self.bot.responder("o que é hash?"))

    def test_ensinar_e_esquecer(self):
        self.assertTrue(self.bot.ensinar("Hash", "Tabela de espalhamento."))
        self.assertEqual(self.bot.responder("o que é hash"), "Tabela de espalhamento.")
        self.assertFalse(self.bot.ensinar("hash", "Nova explicação."))
        self.assertEqual(self.bot.responder("hash"), "Nova explicação.")
        self.assertTrue(self.bot.esquecer("hash"))
        self.assertIsNone(self.bot.responder("hash"))

    def test_termos_em_ordem_alfabetica(self):
        termos = self.bot.conhecimento.inOrder()
        self.assertEqual(termos, sorted(termos))

    def test_arvore_inicial_balanceada(self):
        # 22 termos cabem em 5 níveis (2^5 - 1 = 31)
        self.assertEqual(self.bot.conhecimento.height(), 5)


if __name__ == "__main__":
    unittest.main()
