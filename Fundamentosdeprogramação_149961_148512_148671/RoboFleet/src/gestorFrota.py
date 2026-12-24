import os
import time
from gestorDados import GestorDados
from tarefa import Tarefa


class GestorFrota:
    """Guarda e gere as listas de robos, tarefas e localizacoes"""

    def __init__(self):
        self.lista_robos = []
        self.lista_tarefas = []
        self.lista_localizacoes = []

        # Obter o caminho da pasta data a partir da localizacao deste ficheiro
        pasta_atual = os.path.dirname(os.path.abspath(__file__))
        self.pasta_dados = os.path.join(pasta_atual, "..", "data")

    def carregar_datasets(self):
        """Carrega os ficheiros CSV e cria os respetivos objetos"""

        gestor_dados = GestorDados(self.pasta_dados)

        # Carregar localizacoes
        novas_localizacoes = gestor_dados.carregar_localizacoes()

        lista_codigos_localizacoes = []
        for localizacao in novas_localizacoes:
            lista_codigos_localizacoes.append(localizacao.codigo)

        # Carregar robos
        novos_robos = gestor_dados.carregar_robos(
            lista_codigos_localizacoes
        )

        lista_ids_robos = []
        for robo in novos_robos:
            lista_ids_robos.append(robo.id)

        # Carregar tarefas
        novas_tarefas = gestor_dados.carregar_tarefas(
            lista_codigos_localizacoes,
            lista_ids_robos
        )

        # Atualizar as listas apenas depois de carregar tudo 
        self.lista_localizacoes = novas_localizacoes
        self.lista_robos = novos_robos
        self.lista_tarefas = novas_tarefas

    def listar_robos(self):
        """Devolve os robos ordenados por identificador"""
        lista_ordenada = []

        for robo in self.lista_robos:
            lista_ordenada.append(robo)

        # Ordenacao pelo metodo bubble sort
        for i in range(len(lista_ordenada) - 1):
            for j in range(len(lista_ordenada) - 1 - i):
                if lista_ordenada[j].id > lista_ordenada[j + 1].id:
                    auxiliar = lista_ordenada[j]
                    lista_ordenada[j] = lista_ordenada[j + 1]
                    lista_ordenada[j + 1] = auxiliar

        return lista_ordenada

    def consultar_robo(self, identificador):
        """Procura um robo pelo seu identificador."""

        identificador = identificador.strip().upper()

        for robo in self.lista_robos:
            if robo.id == identificador:
                return robo

        return None

    def listar_localizacoes(self, criterio="codigo"):
        """Devolve as localizacoes ordenadas por nome ou codigo"""

        criterio = criterio.strip().lower()

        if criterio != "nome" and criterio != "codigo":
            raise ValueError("O criterio deve ser nome ou codigo.")

        lista_ordenada = []

        for localizacao in self.lista_localizacoes:
            lista_ordenada.append(localizacao)

        # Ordenacao pelo metodo bubble sort
        for i in range(len(lista_ordenada) - 1):
            for j in range(len(lista_ordenada) - 1 - i):

                if criterio == "nome":
                    valor_atual = lista_ordenada[j].nome.lower()
                    valor_seguinte = lista_ordenada[j + 1].nome.lower()
                else:
                    valor_atual = lista_ordenada[j].codigo
                    valor_seguinte = lista_ordenada[j + 1].codigo

                if valor_atual > valor_seguinte:
                    auxiliar = lista_ordenada[j]
                    lista_ordenada[j] = lista_ordenada[j + 1]
                    lista_ordenada[j + 1] = auxiliar

        return lista_ordenada

    def listar_tarefas(self):
        """Devolve as tarefas ordenadas por identificador"""

        lista_ordenada = []

        for tarefa in self.lista_tarefas:
            lista_ordenada.append(tarefa)

        # Ordenacao pelo metodo bubble sort
        for i in range(len(lista_ordenada) - 1):
            for j in range(len(lista_ordenada) - 1 - i):
                if lista_ordenada[j].id > lista_ordenada[j + 1].id:
                    auxiliar = lista_ordenada[j]
                    lista_ordenada[j] = lista_ordenada[j + 1]
                    lista_ordenada[j + 1] = auxiliar

        return lista_ordenada

    def criar_tarefa(self, identificador, descricao, origem, destino, prioridade):
        """Cria uma nova tarefa"""

        identificador = identificador.strip().upper()
        descricao = descricao.strip()
        origem = origem.strip().upper()
        destino = destino.strip().upper()
        prioridade = prioridade.strip().lower()

        # Verificar se os campos obrigatorios estao preenchidos
        if identificador == "":
            raise ValueError("O identificador nao pode estar vazio.")

        if descricao == "":
            raise ValueError("A descricao nao pode estar vazia.")

        # Verificar se o identificador ja existe
        for tarefa in self.lista_tarefas:
            if tarefa.id == identificador:
                raise ValueError("Ja existe uma tarefa com esse identificador.")

        # Verificar se a origem existe
        origem_existe = False

        for localizacao in self.lista_localizacoes:
            if localizacao.codigo == origem:
                origem_existe = True

        if origem_existe == False:
            raise ValueError("A localizacao de origem nao existe.")

        # Verificar se o destino existe
        destino_existe = False

        for localizacao in self.lista_localizacoes:
            if localizacao.codigo == destino:
                destino_existe = True

        if destino_existe == False:
            raise ValueError("A localizacao de destino nao existe.")

        # Verificar se a prioridade e valida
        if prioridade not in Tarefa.PRIORIDADES_VALIDAS:
            raise ValueError("Prioridade invalida.")

        # Criar a tarefa com estado pendente e sem robo atribuido
        nova_tarefa = Tarefa(
            identificador,
            descricao,
            origem,
            destino,
            prioridade,
            "pendente",
            ""
        )

        self.lista_tarefas.append(nova_tarefa)

        return nova_tarefa

    def atribuir_tarefa(self, identificador_tarefa, identificador_robo):
        """Atribui uma tarefa pendente a um robo disponivel"""

        identificador_tarefa = identificador_tarefa.strip().upper()
        identificador_robo = identificador_robo.strip().upper()

        # Procurar a tarefa
        tarefa_encontrada = None

        for tarefa in self.lista_tarefas:
            if tarefa.id == identificador_tarefa:
                tarefa_encontrada = tarefa

        if tarefa_encontrada == None:
            raise ValueError("A tarefa nao existe.")

        # Verificar se a tarefa esta pendente
        if tarefa_encontrada.estado != "pendente":
            raise ValueError("A tarefa nao esta pendente.")

        # Procurar o robo
        robo_encontrado = None

        for robo in self.lista_robos:
            if robo.id == identificador_robo:
                robo_encontrado = robo

        if robo_encontrado == None:
            raise ValueError("O robo nao existe.")

        # Verificar se o robo esta disponivel
        if robo_encontrado.estado != "disponivel":
            raise ValueError("O robo nao esta disponivel.")

        # Verificar se tem pelo menos 25% de bateria
        if robo_encontrado.bateria < 25:
            raise ValueError("O robo nao tem bateria suficiente. Minimo: 25%.")

        # Atribuir a tarefa ao robo
        tarefa_encontrada.robo_atribuido = robo_encontrado.id
        tarefa_encontrada.estado = "atribuida"

        # Alterar o estado do robo
        robo_encontrado.estado = "ocupado"

        return tarefa_encontrada

    def executar_tarefa(self, identificador_tarefa):
        """Executa uma tarefa atribuida a um robo"""

        identificador_tarefa = identificador_tarefa.strip().upper()

        # Procurar a tarefa
        tarefa_encontrada = None

        for tarefa in self.lista_tarefas:
            if tarefa.id == identificador_tarefa:
                tarefa_encontrada = tarefa

        if tarefa_encontrada == None:
            raise ValueError("A tarefa nao existe.")

        # Verificar se a tarefa pode ser executada
        if tarefa_encontrada.estado != "atribuida" and tarefa_encontrada.estado != "em_execucao":
            raise ValueError("A tarefa nao esta atribuida ou em execucao.")

        # Procurar o robo atribuido
        robo_encontrado = None

        for robo in self.lista_robos:
            if robo.id == tarefa_encontrada.robo_atribuido:
                robo_encontrado = robo

        if robo_encontrado == None:
            raise ValueError("O robo atribuido nao existe.")

        # Verificar se o robo esta ocupado
        if robo_encontrado.estado != "ocupado":
            raise ValueError("O robo nao esta ocupado.")

        # Obter a distancia de referencia da localizacao de destino
        distancia = None

        for localizacao in self.lista_localizacoes:
            if localizacao.codigo == tarefa_encontrada.destino:
                distancia = localizacao.distancia_base

        if distancia == None:
            raise ValueError("A localizacao de destino nao existe.")

        # Calcular o consumo da bateria
        consumo = distancia * 0.2

        # Verificar se o robo tem bateria suficiente
        if consumo > robo_encontrado.bateria:
            raise ValueError("O robo nao tem bateria suficiente para executar a tarefa.")

        # Atualizar a bateria, arredondando a duas casas decimais
        robo_encontrado.bateria = round(
            robo_encontrado.bateria - consumo, 2
        )

        # Atualizar a localizacao do robo
        robo_encontrado.alterar_localizacao(tarefa_encontrada.destino)

        # Atualizar os estados
        tarefa_encontrada.estado = "concluida"
        robo_encontrado.estado = "disponivel"

        return tarefa_encontrada

    def carregar_robo(self, identificador):
        robo = self.consultar_robo(identificador)

        if robo is None:
            raise ValueError("Robo nao encontrado.")

        if robo.estado != "disponivel":
            raise ValueError("O robo nao esta disponivel para carregar.")

        robo.alterar_localizacao("BASE")
        robo.carregar_bateria()
    def atualizar_carregamentos(self):
        """Atualiza a bateria de todos os robos em carregamento"""
        for robo in self.lista_robos:
            robo.atualizar_carregamento()
    
    def editar_tarefa(self, identificador, descricao, origem, destino, prioridade):
        """Edita os dados de uma tarefa"""

        identificador = identificador.strip().upper()
        descricao = descricao.strip()
        origem = origem.strip().upper()
        destino = destino.strip().upper()
        prioridade = prioridade.strip().lower()

        # Procurar a tarefa
        tarefa_encontrada = None

        for tarefa in self.lista_tarefas:
            if tarefa.id == identificador:
                tarefa_encontrada = tarefa

        if tarefa_encontrada == None:
            raise ValueError("A tarefa nao existe.")

        # Nao permitir editar tarefas concluidas ou em execucao
        if tarefa_encontrada.estado == "concluida":
            raise ValueError("Nao e possivel editar uma tarefa concluida.")

        if tarefa_encontrada.estado == "atribuida" or tarefa_encontrada.estado == "em_execucao":
            raise ValueError("Nao e possivel editar uma tarefa que ja foi atribuida.")

        # Verificar se a descricao esta preenchida
        if descricao == "":
            raise ValueError("A descricao nao pode estar vazia.")

        # Verificar se a origem existe
        origem_existe = False

        for localizacao in self.lista_localizacoes:
            if localizacao.codigo == origem:
                origem_existe = True

        if origem_existe == False:
            raise ValueError("A localizacao de origem nao existe.")

        # Verificar se o destino existe
        destino_existe = False

        for localizacao in self.lista_localizacoes:
            if localizacao.codigo == destino:
                destino_existe = True

        if destino_existe == False:
            raise ValueError("A localizacao de destino nao existe.")

        # Verificar se a prioridade e valida
        if prioridade not in Tarefa.PRIORIDADES_VALIDAS:
            raise ValueError("Prioridade invalida.")

        # Atualizar os dados da tarefa
        tarefa_encontrada.descricao = descricao
        tarefa_encontrada.origem = origem
        tarefa_encontrada.destino = destino
        tarefa_encontrada.prioridade = prioridade

        return tarefa_encontrada

    def apagar_tarefa(self, identificador):
        """Apaga uma tarefa pendente ou cancelada"""

        identificador = identificador.strip().upper()

        tarefa_encontrada = None

        # Procurar a tarefa
        for tarefa in self.lista_tarefas:
            if tarefa.id == identificador:
                tarefa_encontrada = tarefa

        if tarefa_encontrada == None:
            raise ValueError("A tarefa nao existe.")

        # Verificar se a tarefa pode ser apagada
        if tarefa_encontrada.estado != "pendente" and tarefa_encontrada.estado != "cancelada":
            raise ValueError("So e possivel apagar tarefas pendentes ou canceladas.")

        # Remover a tarefa da lista
        self.lista_tarefas.remove(tarefa_encontrada)

        return tarefa_encontrada

    def consultar_estado_frota(self):
        """Devolve o estado geral da frota"""

        total_robos = len(self.lista_robos)

        disponiveis = 0
        ocupados = 0
        em_carregamento = 0
        indisponiveis = 0

        soma_baterias = 0

        # Percorrer todos os robos
        for robo in self.lista_robos:

            soma_baterias = soma_baterias + robo.bateria

            if robo.estado == "disponivel":
                disponiveis = disponiveis + 1

            elif robo.estado == "ocupado":
                ocupados = ocupados + 1

            elif robo.estado == "carregamento":
                em_carregamento = em_carregamento + 1

            elif robo.estado == "indisponivel":
                indisponiveis = indisponiveis + 1

        # Calcular a media da bateria
        if total_robos > 0:
            bateria_media = soma_baterias / total_robos
        else:
            bateria_media = 0

        # Devolver os resultados num dicionario
        return {
            "total": total_robos,
            "disponiveis": disponiveis,
            "ocupados": ocupados,
            "em_carregamento": em_carregamento,
            "indisponiveis": indisponiveis,
            "bateria_media": bateria_media
        }
