from controller.controller_nota import lancar_nota, listar_notas, consultar_notas_aluno

def menu_nota():
    while True:
        print("\n--- GESTÃO DE NOTAS ---")
        print("1 - Lançar nota")
        print("2 - Listar todas as notas")
        print("3 - Consultar notas do aluno")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            lancar_nota()
        elif opcao == "2":
            listar_notas()
        elif opcao == "3":
            consultar_notas_aluno()
        elif opcao == "0":
            break
        else:
            print("❌ Opção inválida!")