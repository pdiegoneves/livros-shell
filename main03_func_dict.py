print("****************************************")
print("* Bem vindo a minha biblioteca pessoal *")
print("****************************************")

# LIVRO
# ISBN
# Titulo
# Autor

lista_livros = {}

def cadastrar_livro():
    isbn = input("Digite o ISBN: ")
    titulo = input("Digite o título: ")
    autor = input("Digite o autor: ")
    lista_livros[isbn] = {
        "Titulo": titulo,
        "Autor": autor
    }
    
    
    
def ver_livros():
    for livro in lista_livros:
        print("-------------------")
        print(f"ISBN: {livro}")
        print(f"Titulo: {lista_livros[livro]['Titulo']}")
        print(f"Autor: {lista_livros[livro]['Autor']}")
        print("-------------------")
        
def ver_um_livro(isbn):
    print("-------------------")
    print(f"ISBN: {isbn}")
    print(f"Titulo: {lista_livros[isbn]['Titulo']}")
    print(f"Autor: {lista_livros[isbn]['Autor']}")
    print("-------------------")

while True:
    print("MENU")
    print("1 - Cadastrar um livro")
    print("2 - Ver livro cadastrados")
    print("3 - Ver livro específico")
    print("0 - Sair")
    
    try:
        opcao = int(input("Escolha a sua opção: "))
    except Exception:
        print("Digite um número")
        continue
    
    if opcao == 1:
        print("CADASTRAR LIVRO")
        cadastrar_livro()
        
    elif opcao == 2:
        print("LIVROS CADASTRADOS")
        ver_livros()
    
    elif opcao == 3:
        print("LIVRO CADASTRADO")
        ver_um_livro(input("Digite o ISBN: "))
        
    elif opcao == 0:
        print("SAIR")
        break
    
    else:
        print("Digite uma opção válida")
        continue

