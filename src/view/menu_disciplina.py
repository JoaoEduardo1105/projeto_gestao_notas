from controller.controller_disciplina import cadastrar_disciplina, listar_disciplinas, atualizar_disciplina, excluir_disciplina

def menu_disciplina():
    while True:
        print("\n--- GESTÃO DE DISCIPLINAS ---")
        print("1 - Cadastrar disciplina")
        print("2 - Listar disciplinas")
        print("3 - Atualizar disciplina")
        print("4 - Excluir disciplina")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_disciplina()
        elif opcao == "2":
            listar_disciplinas()
        elif opcao == "3":
            atualizar_disciplina()
        elif opcao == "4":
            excluir_disciplina()
        elif opcao == "0":
            break
        else:
            print("❌ Opção inválida!")