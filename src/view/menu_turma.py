from controller.controller_turma import cadastrar_turma, listar_turmas, atualizar_turma, excluir_turma

def menu_turma():
    while True:
        print("\n--- GESTÃO DE TURMAS ---")
        print("1 - Cadastrar turma")
        print("2 - Listar turmas")
        print("3 - Atualizar turma")
        print("4 - Excluir turma")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_turma()
        elif opcao == "2":
            listar_turmas()
        elif opcao == "3":
            atualizar_turma()
        elif opcao == "4":
            excluir_turma()
        elif opcao == "0":
            break
        else:
            print("❌ Opção inválida!")