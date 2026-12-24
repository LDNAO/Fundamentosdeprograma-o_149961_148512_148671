import time
class Robo:
    """Representa um robo da frota"""

    ESTADOS_VALIDOS = [
        "disponivel",
        "ocupado",
        "carregamento",
        "indisponivel"
    ]

    def __init__(self, identificador, modelo, bateria, localizacao, estado):

        self.id = identificador.strip().upper()
        self.modelo = modelo.strip()
        self.localizacao = localizacao.strip().upper()
        self.estado = estado.strip().lower()

        # Verificar se os campos obrigatorios estao preenchidos
        if self.id == "":
            raise ValueError("O identificador do robo nao pode estar vazio.")

        if self.modelo == "":
            raise ValueError("O modelo do robo nao pode estar vazio.")

        if self.localizacao == "":
            raise ValueError("A localizacao do robo nao pode estar vazia.")

        # Converter e validar a bateria
        try:
            self.bateria = int(bateria)
        except ValueError:
            raise ValueError("A bateria tem de ser um numero inteiro.")

        if self.bateria < 0 or self.bateria > 100:
            raise ValueError("A bateria tem de estar entre 0 e 100.")
        
        self.tempo_inicio_carregamento = None
        self.bateria_inicio_carregamento = self.bateria

        if self.estado == "carregamento":
            self.tempo_inicio_carregamento = time.time()
        # Validar o estado
        if self.estado not in self.ESTADOS_VALIDOS:
            raise ValueError("O estado do robo nao e valido: " + self.estado)
        if self.estado == "carregamento":
            self.tempo_inicio_carregamento = time.time()
    def carregar_bateria(self):
        """Inicia o carregamento da bateria"""
        if self.estado != "carregamento":
            self.estado = "carregamento"
            self.bateria_inicio_carregamento = self.bateria
            self.tempo_inicio_carregamento = time.time()
    def atualizar_carregamento(self):
        """Atualiza a bateria de acordo com o tempo passado"""
        if self.estado == "carregamento":
            tempo_passado = time.time() - self.tempo_inicio_carregamento
            bateria_nova = self.bateria_inicio_carregamento + int(tempo_passado)

            if bateria_nova >= 100:
                self.bateria = 100
                self.estado = "disponivel"
                self.tempo_inicio_carregamento = None
            else:
                self.bateria = bateria_nova

    def alterar_localizacao(self, nova_localizacao):
        """Altera a localizacao do robo."""

        nova_localizacao = nova_localizacao.strip().upper()

        if nova_localizacao == "":
            raise ValueError("A nova localizacao nao pode estar vazia.")

        self.localizacao = nova_localizacao

    def esta_disponivel(self):
        """Verifica se o robo esta disponivel"""

        return self.estado == "disponivel"

    def __str__(self):
        """Devolve uma representacao textual do robo"""

        texto = self.id + " | " + self.modelo
        texto = texto + " | Bateria: " + str(self.bateria) + "%"
        texto = texto + " | Localizacao: " + self.localizacao
        texto = texto + " | Estado: " + self.estado

        return texto