from view.menu_usuario import menu_usuario
from view.menu_curso import menu_curso
from view.menu_disciplina import menu_disciplina
from view.menu_turma import menu_turma
from view.menu_matricula import menu_matricula
from view.menu_nota import menu_nota

def menu_principal_admin(usuario):
    while True:
        print(f"\n===== MENU ADMINISTRADOR ({usuario['nome']}) =====")
        print("1 - Usuários")
        print("2 - Cursos")
        print("3 - Disciplinas")
        print("4 - Turmas")
        print("5 - Matrículas")
        print("6 - Notas")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_usuario()
        elif opcao == "2":
            menu_curso()
        elif opcao == "3":
            menu_disciplina()
        elif opcao == "4":
            menu_turma()
        elif opcao == "5":
            menu_matricula()
        elif opcao == "6":
            menu_nota()
        elif opcao == "0":
            print("Encerrando sessão...")
            break
        else:
            print("❌ Opção inválida!")