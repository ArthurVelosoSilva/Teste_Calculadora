import math

class Calculadora:
    def __init__(self):
        self.historico = []
        self.resultado = 0

    def _validar_argumentos(self, *args):
        for arg in args:
            if not isinstance(arg, (int, float)):
                raise TypeError("Argumentos devem ser numeros")

    def somar(self, a, b):
        self._validar_argumentos(a, b)
        resultado = a + b
        self.historico.append(f"{a} + {b} = {resultado}")
        self.resultado = resultado
        return resultado

    def subtrair(self, a, b):
        self._validar_argumentos(a, b)
        resultado = a - b
        self.historico.append(f"{a} - {b} = {resultado}")
        self.resultado = resultado
        return resultado

    def multiplicar(self, a, b):
        self._validar_argumentos(a, b)
        resultado = a * b
        self.historico.append(f"{a} * {b} = {resultado}")
        self.resultado = resultado
        return resultado

    def dividir(self, a, b):
        self._validar_argumentos(a, b)
        if b == 0:
            raise ValueError("Divisao por zero nao permitida")
        resultado = a / b
        self.historico.append(f"{a} / {b} = {resultado}")
        self.resultado = resultado
        return resultado

    def potencia(self, base, expoente):
        self._validar_argumentos(base, expoente)
        resultado = base ** expoente
        self.historico.append(f"{base} ^ {expoente} = {resultado}")
        self.resultado = resultado
        return resultado

    def limpar_historico(self):
        self.historico.clear()

    def obter_ultimo_resultado(self):
        return self.resultado
