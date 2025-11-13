from controller.controller_usuario import login
from view.menu_principal import menu_principal_admin
from view.menu_professor import menu_professor
from view.menu_aluno import menu_aluno

def iniciar_sistema():
    while True:
        print("\n" + "="*50)
        print("       SISTEMA DE GESTÃO DE NOTAS ACADÊMICAS")
        print("="*50)
        print("1. Fazer Login")
        print("2. Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            usuario = login()
            if usuario:
                if usuario['tipo'] == 'administrador':
                    menu_principal_admin(usuario)
                elif usuario['tipo'] == 'professor':
                    menu_professor(usuario)
                elif usuario['tipo'] == 'aluno':
                    menu_aluno(usuario)
        elif opcao == "2":
            print("👋 Saindo do sistema...")
            break
        else:
            print("❌ Opção inválida!")