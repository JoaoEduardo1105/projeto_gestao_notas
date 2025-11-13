from controller.controller_nota import consultar_notas_aluno_logado

def menu_aluno(usuario):
    while True:
        print(f"\n===== MENU ALUNO ({usuario['nome']}) =====")
        print("1 - Consultar minhas notas")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            consultar_notas_aluno_logado(usuario['id'])
        elif opcao == "0":
            print("Encerrando sessão...")
            break
        else:
            print("❌ Opção inválida!")