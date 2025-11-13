from controller.controller_nota import lancar_nota, listar_notas, consultar_notas_aluno

def menu_professor(usuario):
    while True:
        print(f"\n===== MENU PROFESSOR ({usuario['nome']}) =====")
        print("1 - Lançar notas")
        print("2 - Listar todas as notas")
        print("3 - Consultar notas de aluno")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            lancar_nota()
        elif opcao == "2":
            listar_notas()
        elif opcao == "3":
            consultar_notas_aluno()
        elif opcao == "0":
            print("Encerrando sessão...")
            break
        else:
            print("❌ Opção inválida!")