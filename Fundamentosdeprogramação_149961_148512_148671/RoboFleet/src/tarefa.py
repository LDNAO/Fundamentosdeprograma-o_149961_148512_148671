class Tarefa:
    """Representa uma tarefa que pode ser atribuida a um robo"""

    PRIORIDADES_VALIDAS = ["baixa", "media", "alta"]

    ESTADOS_VALIDOS = [
        "pendente",
        "atribuida",
        "em_execucao",
        "concluida",
        "cancelada"
    ]

    def __init__(self, identificador, descricao, origem, destino,
                 prioridade, estado, robo_atribuido=""):

        self.id = identificador.strip().upper()
        self.descricao = descricao.strip()
        self.origem = origem.strip().upper()
        self.destino = destino.strip().upper()
        self.prioridade = prioridade.strip().lower()
        self.estado = estado.strip().lower()
        self.robo_atribuido = robo_atribuido.strip().upper()

        # Verificar os campos obrigatorios
        if self.id == "":
            raise ValueError("O identificador da tarefa nao pode estar vazio.")

        if self.descricao == "":
            raise ValueError("A descricao da tarefa nao pode estar vazia.")

        if self.origem == "":
            raise ValueError("A origem da tarefa nao pode estar vazia.")

        if self.destino == "":
            raise ValueError("O destino da tarefa nao pode estar vazio.")

        # Verificar a prioridade
        if self.prioridade not in self.PRIORIDADES_VALIDAS:
            raise ValueError("A prioridade da tarefa nao e valida.")

        # Verificar o estado
        if self.estado not in self.ESTADOS_VALIDOS:
            raise ValueError("O estado da tarefa nao e valido.")

        # Verificar se a tarefa tem um robo atribuido
        if self.estado == "atribuida" or self.estado == "em_execucao":
            if self.robo_atribuido == "":
                raise ValueError("Esta tarefa tem de ter um robo atribuido.")

        # Verificar se uma tarefa pendente ou cancelada nao tem robo
        if self.estado == "pendente" or self.estado == "cancelada":
            if self.robo_atribuido != "":
                raise ValueError(
                    "Uma tarefa pendente ou cancelada nao pode ter um robo atribuido."
                )

    def __str__(self):
        """Devolve uma representacao textual da tarefa"""

        if self.robo_atribuido == "":
            nome_robo = "Nenhum"
        else:
            nome_robo = self.robo_atribuido

        texto = self.id + " | " + self.descricao
        texto = texto + " | " + self.origem + " -> " + self.destino
        texto = texto + " | Prioridade: " + self.prioridade
        texto = texto + " | Estado: " + self.estado
        texto = texto + " | Robo: " + nome_robo

        return texto

