import unittest
from src.calculadora import Calculadora

class TestCalculadoraUnidade(unittest.TestCase):

    def test_entrada_saida_soma(self):
        calc = Calculadora()
        resultado = calc.somar(5, 3)
        self.assertEqual(resultado, 8)
        self.assertEqual(calc.obter_ultimo_resultado(), 8)

    def test_entrada_saida_subtracao(self):
        calc = Calculadora()
        resultado = calc.subtrair(10, 4)
        self.assertEqual(resultado, 6)
        self.assertEqual(calc.obter_ultimo_resultado(), 6)

    def test_entrada_saida_multiplicacao(self):
        calc = Calculadora()
        resultado = calc.multiplicar(3, 7)
        self.assertEqual(resultado, 21)
        self.assertEqual(calc.obter_ultimo_resultado(), 21)

    def test_entrada_saida_divisao(self):
        calc = Calculadora()
        resultado = calc.dividir(20, 5)
        self.assertEqual(resultado, 4)
        self.assertEqual(calc.obter_ultimo_resultado(), 4)

    def test_tipagem_invalida(self):
        calc = Calculadora()
        with self.assertRaises(TypeError):
            calc.somar("5", 3)
        with self.assertRaises(TypeError):
            calc.subtrair(10, "2")
        with self.assertRaises(TypeError):
            calc.multiplicar(None, 2)
        with self.assertRaises(TypeError):
            calc.dividir(10, [])
        with self.assertRaises(TypeError):
            calc.potencia("a", 2)

    def test_consistencia_historico(self):
        calc = Calculadora()
        calc.somar(2, 3)
        calc.multiplicar(4, 5)
        self.assertEqual(len(calc.historico), 2)
        self.assertIn("2 + 3 = 5", calc.historico)
        self.assertIn("4 * 5 = 20", calc.historico)

    def test_inicializacao(self):
        calc = Calculadora()
        self.assertEqual(calc.resultado, 0)
        self.assertEqual(len(calc.historico), 0)

    def test_modificacao_historico(self):
        calc = Calculadora()
        calc.somar(1, 1)
        self.assertEqual(len(calc.historico), 1)
        calc.limpar_historico()
        self.assertEqual(len(calc.historico), 0)

    def test_limite_inferior(self):
        calc = Calculadora()
        resultado = calc.somar(0, 5)
        self.assertEqual(resultado, 5)
        resultado = calc.multiplicar(-1e-10, 2)
        self.assertEqual(resultado, -2e-10)

    def test_limite_superior(self):
        calc = Calculadora()
        resultado = calc.somar(1e10, 1e10)
        self.assertEqual(resultado, 2e10)
        resultado = calc.potencia(10, 100)
        self.assertTrue(resultado > 0)

    def test_divisao_por_zero(self):
        calc = Calculadora()
        with self.assertRaises(ValueError):
            calc.dividir(10, 0)

    def test_fluxos_divisao(self):
        calc = Calculadora()
        resultado = calc.dividir(10, 2)
        self.assertEqual(resultado, 5)
        with self.assertRaises(ValueError):
            calc.dividir(10, 0)

    def test_mensagens_erro(self):
        calc = Calculadora()
        try:
            calc.dividir(5, 0)
        except ValueError as e:
            self.assertEqual(str(e), "Divisao por zero nao permitida")
