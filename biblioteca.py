import os

def voltar_menu():
    input("\nPara voltar ao menu, pressione ENTER: ")
    limpar_tela()
    return

def mostrar_livros():
    for item in biblioteca['livros']:
        if item in biblioteca['emprestados']:
            print(f'{item} - Emprestado')
            
        else:
            print(f'{item} - Disponível')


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
            limpar_tela()
            print("Livro cadastrado com sucesso.\n")
        mostrar_livros()
        voltar_menu()

def listar_livros():
    limpar_tela()
    
    if not biblioteca['livros']:
        
        print("Não há livros cadastrados.")
        voltar_menu()
    
        
    else:
        print("Livros disponíveis:\n")
        mostrar_livros()
                
        voltar_menu()
    
def emprestar_livro():
    
    limpar_tela()
    
    if not biblioteca['livros']:
        print("Não há livros para emprestar.")
        voltar_menu()
    
    else:
        print("Livros disponíveis:\n")
        mostrar_livros()
        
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
                limpar_tela()
                print("Livro emprestado com sucesso.")
                voltar_menu()
        
        
def devolver_livro():
    
    limpar_tela()
    
    if not biblioteca['emprestados']:
        print("Não há livros para serem devolvidos.")
        voltar_menu()
        
    else:
    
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
             
        voltar_menu()

    
def editar_livro():
    
    limpar_tela()
    
    if not biblioteca['livros']:
        print("Não há livros para serem editados.")
        voltar_menu()
        
    else:
        
        
        
        while True:
            
            print("Livros disponíveis: \n")
            mostrar_livros()
            
            escolha = input("\nDigite o livro que deseja editar: ").strip().title()
            
            if escolha not in biblioteca['livros']:
                limpar_tela()
                print("Este livro não está na lista.")
            
            else:
                novo_nome = input("Digite o novo nome: ").strip().title()
                
                if novo_nome in biblioteca['livros']:
                    print("Já existe um livro com esse nome.")
                    continue
                
                else:
                    indice = biblioteca['livros'].index(escolha)
                    biblioteca['livros'][indice] = novo_nome
                    
                
            if escolha in biblioteca['emprestados']:
                indice = biblioteca['emprestados'].index(escolha)
                biblioteca['emprestados'][indice] = novo_nome
                
            limpar_tela()
                
            print("Nome do livro atualizado com sucesso.\n")
            
            mostrar_livros()
                
            voltar_menu()
        
    
def remover_livro():
    
    limpar_tela()
    
    if not biblioteca['livros']:
        print("Não há livros listados.")
        voltar_menu()
    
    else:
        while True:
            
            print("Livros disponíveis: \n")
            
            mostrar_livros()
            
            escolha = input("\nDigite o nome do livro que deseja remover: ").strip().title()
            
            if escolha not in biblioteca['livros']:
                print("Este livro não está listado.")
                limpar_tela()
                continue
            
            biblioteca['livros'].remove(escolha)
            
            if escolha in biblioteca['emprestados']:
                biblioteca['emprestados'].remove(escolha)
            
            limpar_tela()
            print("Livro removido com sucesso.")
            
            if not biblioteca['livros']:
                print('\nNão há livros listados.')
                
            else:
                mostrar_livros()
                
            voltar_menu()


def buscar_livro():
    
    limpar_tela()
    
    if not biblioteca['livros']:
        print("Não há livros para serem buscados.")
        voltar_menu()
        
    else:
        mostrar_livros()
    
    
def adicionados():
    
    limpar_tela()
    
    if not biblioteca['livrosadd']:
        print("Nenhum livro foi adicionado.")
        voltar_menu()
        
    else:
        print("Livros adicionados: ")
        for item in biblioteca['livrosadd']:
            print(item)
            
        voltar_menu()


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
