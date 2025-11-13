from controller.controller_usuario import cadastrar_usuario, listar_usuarios, atualizar_usuario, excluir_usuario

def menu_usuario():
    while True:
        print("\n--- GESTÃO DE USUÁRIOS ---")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuários")
        print("3 - Atualizar usuário")
        print("4 - Excluir usuário")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            listar_usuarios()
        elif opcao == "3":
            atualizar_usuario()
        elif opcao == "4":
            excluir_usuario()
        elif opcao == "0":
            break
        else:
            print("❌ Opção inválida!")