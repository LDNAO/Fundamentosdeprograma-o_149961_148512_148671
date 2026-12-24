import math


class Localizacao:
    """Representa uma localizacao do ambiente simulado"""

    def __init__(self, codigo, nome, distancia_base):

        self.codigo = codigo.strip().upper()
        self.nome = nome.strip()

        # Verificar os campos obrigatorios
        if self.codigo == "":
            raise ValueError("O codigo da localizacao nao pode estar vazio.")

        if self.nome == "":
            raise ValueError("O nome da localizacao nao pode estar vazio.")

        # Converter a distancia para numero decimal
        try:
            self.distancia_base = float(distancia_base)
        except ValueError:
            raise ValueError("A distancia a base tem de ser um numero.")

        # Verificar se a distancia e um numero valido
        if not math.isfinite(self.distancia_base):
            raise ValueError("A distancia a base tem de ser um numero finito.")

        if self.distancia_base < 0:
            raise ValueError("A distancia a base nao pode ser negativa.")

    def __str__(self):
        """Devolve uma representacao textual da localizacao"""

        texto = self.codigo + " | " + self.nome
        texto = texto + " | Distancia a base: " + str(self.distancia_base)

        return texto
