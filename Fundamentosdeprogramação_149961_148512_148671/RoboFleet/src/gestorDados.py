import os

from localizacao import Localizacao
from robo import Robo
from tarefa import Tarefa


class GestorDados:
    """Le os ficheiros CSV e cria listas de objetos"""

    def __init__(self, pasta_dados):
        self.pasta_dados = pasta_dados

    def ler_csv(self, nome_ficheiro, colunas_esperadas):
        """Le um CSV e devolve uma matriz com os dados"""

        caminho = os.path.join(self.pasta_dados, nome_ficheiro)

        with open(caminho, "r", encoding="utf-8-sig") as ficheiro:

            linha_cabecalho = ficheiro.readline().strip()

            separador = ","

            if ";" in linha_cabecalho and "," not in linha_cabecalho:
                separador = ";"

            cabecalho = linha_cabecalho.split(separador)

            for i in range(len(cabecalho)):
                cabecalho[i] = cabecalho[i].strip()

            if cabecalho != colunas_esperadas:
                raise ValueError(
                    "O cabecalho do ficheiro " +
                    nome_ficheiro + " nao e o esperado."
                )

            matriz = []
            numero_linha = 1

            for linha in ficheiro:
                numero_linha = numero_linha + 1
                linha = linha.strip()

                if linha != "":
                    campos = linha.split(separador)

                    for i in range(len(campos)):
                        campos[i] = campos[i].strip()

                    if len(campos) != len(colunas_esperadas):
                        raise ValueError(
                            "Numero de campos incorreto na linha " +
                            str(numero_linha) + " do ficheiro " +
                            nome_ficheiro + "."
                        )

                    matriz.append(campos)

        return matriz

    def carregar_localizacoes(self):
        colunas = ["codigo", "nome", "distancia_base"]
        matriz = self.ler_csv("locations.csv", colunas)

        lista_localizacoes = []
        lista_codigos = []
        numero_linha = 1

        for linha in matriz:
            numero_linha = numero_linha + 1

            try:
                localizacao = Localizacao(
                    linha[0], linha[1], linha[2]
                )
            except ValueError as erro:
                raise ValueError(
                    "ERRO em locations.csv, linha " +
                    str(numero_linha) + ": " + str(erro)
                )

            if localizacao.codigo in lista_codigos:
                raise ValueError(
                    "Codigo de localizacao repetido: " +
                    localizacao.codigo
                )

            lista_codigos.append(localizacao.codigo)
            lista_localizacoes.append(localizacao)

        return lista_localizacoes

    def carregar_robos(self, lista_codigos_localizacoes):
        colunas = ["id", "modelo", "bateria", "localizacao", "estado"]
        matriz = self.ler_csv("robots.csv", colunas)

        lista_robos = []
        lista_ids = []
        numero_linha = 1

        for linha in matriz:
            numero_linha = numero_linha + 1

            try:
                robo = Robo(
                    linha[0], linha[1], linha[2],
                    linha[3], linha[4]
                )
            except ValueError as erro:
                raise ValueError(
                    "ERRO em robots.csv, linha " +
                    str(numero_linha) + ": " + str(erro)
                )

            if robo.id in lista_ids:
                raise ValueError(
                    "Identificador de robo repetido: " + robo.id
                )

            if robo.localizacao not in lista_codigos_localizacoes:
                raise ValueError(
                    "Localizacao inexistente para o robo " + robo.id
                )

            lista_ids.append(robo.id)
            lista_robos.append(robo)

        return lista_robos

    def carregar_tarefas(self, lista_codigos_localizacoes, lista_ids_robos):
        colunas = [
            "id", "descricao", "origem", "destino",
            "prioridade", "estado", "robo_atribuido"
        ]

        matriz = self.ler_csv("tasks.csv", colunas)

        lista_tarefas = []
        lista_ids = []
        numero_linha = 1

        for linha in matriz:
            numero_linha = numero_linha + 1

            try:
                tarefa = Tarefa(
                    linha[0], linha[1], linha[2],
                    linha[3], linha[4], linha[5], linha[6]
                )
            except ValueError as erro:
                raise ValueError(
                    "ERRO em tasks.csv, linha " +
                    str(numero_linha) + ": " + str(erro)
                )

            if tarefa.id in lista_ids:
                raise ValueError(
                    "Identificador de tarefa repetido: " + tarefa.id
                )

            if tarefa.origem not in lista_codigos_localizacoes:
                raise ValueError(
                    "Origem inexistente na tarefa " + tarefa.id
                )

            if tarefa.destino not in lista_codigos_localizacoes:
                raise ValueError(
                    "Destino inexistente na tarefa " + tarefa.id
                )

            if tarefa.robo_atribuido != "":
                if tarefa.robo_atribuido not in lista_ids_robos:
                    raise ValueError(
                        "Robo inexistente na tarefa " + tarefa.id
                    )

            lista_ids.append(tarefa.id)
            lista_tarefas.append(tarefa)

        return lista_tarefas

