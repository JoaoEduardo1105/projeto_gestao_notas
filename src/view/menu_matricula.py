from controller.controller_matricula import cadastrar_matricula, listar_matriculas, excluir_matricula

def menu_matricula():
    while True:
        print("\n--- GESTÃO DE MATRÍCULAS ---")
        print("1 - Realizar matrícula")
        print("2 - Listar matrículas")
        print("3 - Cancelar matrícula")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_matricula()
        elif opcao == "2":
            listar_matriculas()
        elif opcao == "3":
            excluir_matricula()
        elif opcao == "0":
            break
        else:
            print("❌ Opção inválida!")