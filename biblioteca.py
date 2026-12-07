import os

def limpar_tela():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

    
def menu():
    
    limpar_tela()
    
    while True:
        
        print("==== MENU ====")
        print("\n1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Emprestar livro")
        print("4 - Devolver livro")
        print("5 - Editar livro")
        print("6 - Remover livro")
        print("7 - Buscar livro")
        print("8 - Livros adicionados")
        print("9 - Sair")
        escolha = input("\nEscolha uma opção: ")
        
        if escolha not in opcoes:
            limpar_tela()
            print("Opção inválida.")
            
        else:
            opcoes[escolha]()
    

def cadastrar_livro():
    
    limpar_tela()
    
    while True:
    
        escolha = input("Digite o livro que deseja cadastrar: ").strip().title()
        
        if escolha in biblioteca['livros']:
            print("Livro já cadastrado.")
            continue
        
        else:
            biblioteca['livros'].append(escolha)
            biblioteca['livrosadd'].append(escolha)
            print("Livro cadastrado com sucesso.")
            input("Para voltar ao menu, digite ENTER: ")
            limpar_tela()
            return

def listar_livros():
    limpar_tela()
    
    if not biblioteca['livros']:
        
        print("Não há livros cadastrados.")
        input("\nPara voltar ao menu, presione ENTER: ")
        limpar_tela()
        return
    
        
    else:
        for item in biblioteca['livros']:
            if item in biblioteca['emprestados']:
                print(f'{item} - Emprestado')
            
            else:
                print(f'{item} - Disponível')
                
        input("\nPara voltar ao menu, digite ENTER: ")
        limpar_tela()
        return
    
def emprestar_livro():
    
    limpar_tela()
    
    if not biblioteca['livros']:
        print("Não há livros para emprestar.")
        input("Para voltar ao menu, pressione ENTER: ")
        limpar_tela()
        return
    
    for item in biblioteca['livros']:
        
        if item in biblioteca['emprestados']:
            print(f'{item} - Emprestado')
            
        else:
            print(f'{item} - Disponível')
    
    while True:
        
        escolha = input("\nDigite o livro que deseja emprestar: ").strip().title()
        
        if escolha in biblioteca['emprestados']:
            print("Livro já emprestado.")
            continue
            
        elif escolha not in biblioteca['livros']:
            print("O livro não está listado.")
            continue
            
        else:
            biblioteca['emprestados'].append(escolha)
            print("Livro emprestado com sucesso.")
            input("Para voltar ao menu, pressione ENTER: ")
            return
    
def devolver_livro():
    
    limpar_tela()
    
    if not biblioteca['emprestados']:
        print("Não há livros para serem devolvidos.")
        input("Para voltar ao menu, pressione ENTER: ")
        limpar_tela()
        return
    
    for item in biblioteca['emprestados']:
        print(item)
        
    escolha = input("Digite o livro que deseja devolver: ").strip().title()
    
    if escolha not in biblioteca['emprestados']:
        print("Este livro não está listado.")
        
    elif escolha in biblioteca['emprestados']:
         biblioteca['emprestados'].remove(escolha)
         print("Livro devolvido com sucesso.")
         
    else:
         print("Este livro não está emprestado")
         
    input("Para voltar ao menu, pressione ENTER: ")
    limpar_tela()
    return
    
    
def editar_livro():
    limpar_tela()
    print("olá")
    
    
def remover_livro():
    limpar_tela()
    print("olá")
    
    
def buscar_livro():
    limpar_tela()
    print("olá")
    
    
def adicionados():
    
    limpar_tela()
    
    print("Livros adicionados: ")
    
    if not biblioteca['livrosadd']:
        print("Nenhum livro foi adicionado.")
        input("Para voltar ao menu, pressione ENTER: ")
        limpar_tela()
        return
        
    else:
        for item in biblioteca['livrosadd']:
            print(item)
            
        input("Para voltar ao menu, pressione ENTER: ")
        limpar_tela()
        return


def sair():
    limpar_tela()
    print("Até mais!")
    exit()
    

biblioteca = {
    "livros": [],
    "livrosadd": [],
    "emprestados": []

}

opcoes = {
    "1": cadastrar_livro,
    "2": listar_livros,
    "3": emprestar_livro,
    "4": devolver_livro,
    "5": editar_livro,
    "6": remover_livro,
    "7": buscar_livro,
    "8": adicionados,
    "9": sair
}

menu()
