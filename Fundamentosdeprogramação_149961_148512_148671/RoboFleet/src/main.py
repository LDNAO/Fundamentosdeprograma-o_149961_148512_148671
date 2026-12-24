from gestorFrota import GestorFrota


def mostrar_menu():
    print("\n=============== ROBOFLEET ===============")
    print("1. Carregar datasets")
    print("2. Listar robos")
    print("3. Consultar robo")
    print("4. Listar localizacoes")
    print("5. Criar tarefa")
    print("6. Listar tarefas")
    print("7. Atribuir tarefa a um robo")
    print("8. Executar tarefa")
    print("9. Carregar bateria de um robo")
    print("10. Consultar estado da frota")
    print("11. Editar tarefa")
    print("12. Apagar tarefa")
    print("0. Sair")


def main():
    gestor = GestorFrota()
    dados_carregados = False
    sair = False

    while sair == False:
        gestor.atualizar_carregamentos()
        mostrar_menu()

        # Ler a opcao escolhida
        try:
            opcao = int(input("Escolha uma opcao: "))
        except ValueError:
            print("ERRO: introduza um numero inteiro.")
            continue

        # Sair do programa
        if opcao == 0:
            sair = True
            print("A sair do RoboFleet. Ate breve!")

        # Carregar datasets
        elif opcao == 1:
            try:
                gestor.carregar_datasets()
                dados_carregados = True

                print("\nDatasets carregados com sucesso!")
                print("Robos:", len(gestor.lista_robos))
                print("Localizacoes:", len(gestor.lista_localizacoes))
                print("Tarefas:", len(gestor.lista_tarefas))

            except (OSError, ValueError) as erro:
                dados_carregados = False
                print("Nao foi possivel carregar os datasets:", erro)

        # Listar robos
        elif opcao == 2:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                print("\n--- LISTA DE ROBOS ---")
                for robo in gestor.listar_robos():
                    print(robo)

        # Consultar robo
        elif opcao == 3:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                try:
                    identificador = input("Introduza o ID do robo: ")
                    robo = gestor.consultar_robo(identificador)

                    if robo == None:
                        print("Nao existe nenhum robo com esse identificador.")
                    else:
                        print(robo)

                except ValueError as erro:
                    print("ERRO:", erro)

        # Listar localizacoes
        elif opcao == 4:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                print("\n--- LISTA DE LOCALIZACOES ---")
                criterio = input("Ordenar por nome ou codigo? ").strip().lower()

                try:
                    for localizacao in gestor.listar_localizacoes(criterio):
                        print(localizacao)
                except ValueError as erro:
                    print("ERRO: " + str(erro))

        # Criar tarefa
        elif opcao == 5:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                try:
                    print("\n--- CRIAR TAREFA ---")

                    identificador = input("ID da tarefa: ")
                    descricao = input("Descricao: ")
                    origem = input("Codigo da localizacao de origem: ")
                    destino = input("Codigo da localizacao de destino: ")
                    prioridade = input("Prioridade (baixa, media, alta): ")

                    tarefa = gestor.criar_tarefa(
                        identificador,
                        descricao,
                        origem,
                        destino,
                        prioridade
                    )

                    print("\nTarefa criada com sucesso!")
                    print(tarefa)

                except ValueError as erro:
                    print("ERRO:", erro)

        # Listar tarefas
        elif opcao == 6:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                print("\n--- LISTA DE TAREFAS ---")
                for tarefa in gestor.listar_tarefas():
                    print(tarefa)

        # Atribuir tarefa
        elif opcao == 7:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                try:
                    print("\n--- ATRIBUIR TAREFA A UM ROBO ---")

                    identificador_tarefa = input("ID da tarefa: ")
                    identificador_robo = input("ID do robo: ")

                    tarefa = gestor.atribuir_tarefa(
                        identificador_tarefa,
                        identificador_robo
                    )

                    print("\nTarefa atribuida com sucesso!")
                    print(tarefa)

                except ValueError as erro:
                    print("ERRO:", erro)

        # Executar tarefa
        elif opcao == 8:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                try:
                    print("\n--- EXECUTAR TAREFA ---")

                    identificador_tarefa = input("ID da tarefa: ")

                    tarefa = gestor.executar_tarefa(identificador_tarefa)

                    print("\nTarefa executada com sucesso!")
                    print(tarefa)

                    robo = gestor.consultar_robo(tarefa.robo_atribuido)
                    print(robo)

                except ValueError as erro:
                    print("ERRO:", erro)

        # Carregar bateria
        elif opcao == 9:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                try:
                    print("\n--- CARREGAR BATERIA ---")

                    identificador_robo = input("ID do robo: ")
                    robo = gestor.carregar_robo(identificador_robo)
                    print("\nBateria carregada com sucesso!")

                except ValueError as erro:
                    print("ERRO:", erro)

        # Consultar estado da frota
        elif opcao == 10:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                estado = gestor.consultar_estado_frota()

                print("\n--- ESTADO GERAL DA FROTA ---")
                print("Total de robos:", estado["total"])
                print("Robos disponiveis:", estado["disponiveis"])
                print("Robos ocupados:", estado["ocupados"])
                print("Robos em carregamento:", estado["em_carregamento"])
                print("Robos indisponiveis:", estado["indisponiveis"])
                print("Bateria media: {:.2f}%".format(estado["bateria_media"]))

        # Editar tarefa
        elif opcao == 11:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                try:
                    print("\n--- EDITAR TAREFA ---")

                    identificador = input("ID da tarefa: ")
                    descricao = input("Nova descricao: ")
                    origem = input("Novo codigo de origem: ")
                    destino = input("Novo codigo de destino: ")
                    prioridade = input("Nova prioridade (baixa, media, alta): ")

                    tarefa = gestor.editar_tarefa(
                        identificador,
                        descricao,
                        origem,
                        destino,
                        prioridade
                    )

                    print("\nTarefa editada com sucesso!")
                    print(tarefa)

                except ValueError as erro:
                    print("ERRO:", erro)

        # Apagar tarefa
        elif opcao == 12:
            if dados_carregados == False:
                print("ERRO: Datasets nao foram carregados.")
            else:
                try:
                    print("\n--- APAGAR TAREFA ---")

                    identificador = input("ID da tarefa que pretende apagar: ")

                    confirmacao = input(
                        "Tem a certeza que pretende apagar esta tarefa? (s/n): "
                    )

                    confirmacao = confirmacao.strip().lower()

                    if confirmacao == "s":
                        tarefa = gestor.apagar_tarefa(identificador)

                        print("\nTarefa apagada com sucesso!")
                        print(tarefa)

                    elif confirmacao == "n":
                        print("\nOperacao cancelada.")

                    else:
                        print("\nResposta invalida. Introduza s ou n.")

                except ValueError as erro:
                    print("ERRO:", erro)

        # Opcao inexistente
        else:
            print("Opcao invalida. Escolha um numero entre 0 e 12.")


if __name__ == "__main__":
    main()
