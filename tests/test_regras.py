from decimal import Decimal
import unittest

from backend.regras import formatar_moeda, indicadores, validar_produto


class TestRegras(unittest.TestCase):
    def test_indicadores(self):
        dados = [
            {"preco": Decimal("248.00"), "quantidade": 100},
            {"preco": Decimal("280.54"), "quantidade": 98},
            {"preco": Decimal("34.50"), "quantidade": 10},
            {"preco": Decimal("360.00"), "quantidade": 60},
            {"preco": Decimal("70.00"), "quantidade": 20},
        ]
        self.assertEqual(indicadores(dados), (5, 0, Decimal("75637.92")))
        self.assertEqual(formatar_moeda(indicadores(dados)[2]), "75.637,92")
        self.assertEqual(indicadores([]), (0, 0, Decimal("0.00")))

    def test_estoque_baixo(self):
        self.assertEqual(indicadores([{"preco": 10, "quantidade": 5}])[1], 1)
        self.assertEqual(indicadores([{"preco": 10, "quantidade": 6}])[1], 0)

    def test_cadastro_valido(self):
        self.assertEqual(validar_produto("Produto 2", "0012", "1.234,56", "0"),
                         ("Produto 2", "0012", Decimal("1234.56"), 0))
        self.assertEqual(validar_produto("Produto", "1", "199.90", "10")[2],
                         Decimal("199.90"))

    def test_cadastro_invalido(self):
        for dados in [("", "1", "10", "1"), ("A", "ABC", "10", "1"),
                      ("A", "12345678901234", "10", "1"), ("A", "1", "-1", "1"),
                      ("A", "1", "NaN", "1"), ("A", "1", "10.001", "1"),
                      ("A", "1", "10", "-1"), ("A", "1", "10", "1.5")]:
            with self.subTest(dados=dados), self.assertRaises(ValueError):
                validar_produto(*dados)


if __name__ == "__main__":
    unittest.main()
