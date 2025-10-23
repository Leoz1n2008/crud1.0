import sqlite3
import getpass

# Conectar ao banco
conn = sqlite3.connect('controle_usuario.db')  # Altere para o caminho do seu banco
cursor = conn.cursor()


# Funções de autenticação
def cadastrar_usuario():
    username = input("Digite o nome de usuário: ")
    senha = getpass.getpass("Digite a senha: ")

    try:
        cursor.execute("INSERT INTO usuarios (username, senha) VALUES (?, ?)", (username, senha))
        conn.commit()
        print("Usuário cadastrado com sucesso!")
    except sqlite3.IntegrityError:
        print("Usuário já existe.")


def login():
    username = input("Usuário: ")
    senha = getpass.getpass("Senha: ")
    cursor.execute("SELECT * FROM usuarios WHERE username = ? AND senha = ?", (username, senha))
    if cursor.fetchone():
        print("Login bem-sucedido!")
        return True
    else:
        print("Usuário ou senha inválidos.")
        return False


# Funções de produto
def cadastrar_produto():
    nome = input("Nome do produto: ")
    preco = float(input("Preço: "))
    quantidade = int(input("Quantidade: "))

    cursor.execute("INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)", (nome, preco, quantidade))
    conn.commit()
    print("Produto cadastrado!")


def listar_produtos():
    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()
    print("\n--- Lista de Produtos ---")
    for p in produtos:
        print(f"ID: {p[0]} | Nome: {p[1]} | Preço: R${p[2]:.2f} | Quantidade: {p[3]}")
    print("--------------------------\n")


def editar_produto():
    listar_produtos()
    produto_id = int(input("Digite o ID do produto que deseja editar: "))
    novo_nome = input("Novo nome: ")
    novo_preco = float(input("Novo preço: "))
    nova_qtd = int(input("Nova quantidade: "))

    cursor.execute("UPDATE produtos SET nome=?, preco=?, quantidade=? WHERE id=?",
                   (novo_nome, novo_preco, nova_qtd, produto_id))
    conn.commit()
    print("Produto atualizado com sucesso.")


def vender_produto():
    listar_produtos()
    produto_id = int(input("Digite o ID do produto que deseja vender: "))
    qtd_venda = int(input("Quantidade a vender: "))

    cursor.execute("SELECT quantidade FROM produtos WHERE id=?", (produto_id,))
    resultado = cursor.fetchone()

    if resultado and resultado[0] >= qtd_venda:
        nova_qtd = resultado[0] - qtd_venda
        cursor.execute("UPDATE produtos SET quantidade=? WHERE id=?", (nova_qtd, produto_id))
        conn.commit()
        print("Venda realizada com sucesso.")
    else:
        print("Quantidade insuficiente ou produto não encontrado.")


# Menu principal
def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Cadastrar Produto")
        print("2. Listar Produtos")
        print("3. Editar Produto")
        print("4. Vender Produto")
        print("5. Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            cadastrar_produto()
        elif escolha == '2':
            listar_produtos()
        elif escolha == '3':
            editar_produto()
        elif escolha == '4':
            vender_produto()
        elif escolha == '5':
            print("Saindo...")
            break
        else:
            print("Opção inválida.")


# Execução principal
def main():
    print("Bem-vindo ao sistema!")
    while True:
        print("\n1. Login")
        print("2. Cadastrar novo usuário")
        print("3. Sair")
        opcao = input("Escolha: ")

        if opcao == '1':
            if login():
                menu()
        elif opcao == '2':
            cadastrar_usuario()
        elif opcao == '3':
            print("Encerrando sistema.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
    conn.close()
