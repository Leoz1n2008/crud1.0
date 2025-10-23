from services import criar_usuario, listar_usuario, excluir_usuario, editar_usuario
def menu ():
     while True:
        print(f'{30*"-"} MENU {30*"-"}')
        print('1- Criar Usuário')
        print('2- listar Usuário')
        print('3- Excluir Usuário')
        print('4- Editar Usuário')
        print('5- Sair do Sistema')

        opcao = input('Escolha uma opcão: ')

        if opcao == "1":
          criar_usuario('nome','email', 'senha')
        elif opcao == "2":
          listar_usuario()
        elif opcao == "3":
          excluir_usuario()
        elif opcao == "4":
          editar_usuario()
        elif opcao == "5":
           print('Saindo do sistema...')
           break
        else :
           print('Opção inválida !')

if __name__ == "__main__":
   menu()
          

    