from controller.controller_curso import cadastrar_curso, listar_cursos, atualizar_curso, excluir_curso

def menu_curso():
    while True:
        print("\n--- GESTÃO DE CURSOS ---")
        print("1 - Cadastrar curso")
        print("2 - Listar cursos")
        print("3 - Atualizar curso")
        print("4 - Excluir curso")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_curso()
        elif opcao == "2":
            listar_cursos()
        elif opcao == "3":
            atualizar_curso()
        elif opcao == "4":
            excluir_curso()
        elif opcao == "0":
            break
        else:
            print("❌ Opção inválida!")