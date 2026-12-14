import os

def carregar_dados():
    try:
        with open("livros.txt", "r", encoding="utf-8") as arq:
            for linha in arq:
                biblioteca['livros'].append(linha.strip())
                
    except FileNotFoundError:
        pass
    
    try:
        
        with open("emprestados.txt" , "r", encoding="utf-8") as arq:
            for linha in arq:
                biblioteca['emprestados'].append(linha.strip())
                
    except FileNotFoundError:
        pass
    
    try:
        with open("adicionados.txt", "r", encoding="utf-8") as arq:
            for linha in arq:
                biblioteca['livrosadd'].append(linha.strip())
                
    except FileNotFoundError:
        pass
    
    for livro in biblioteca['emprestados']:
        if livro not in biblioteca['livros']:
            print(f'Inconsistência encontrada: {livro}')
            
    if len(biblioteca['emprestados']) != len(set(biblioteca['emprestados'])):
        print("Inconsistência encontrada: livros emprestados duplicados.")

def salvar_dados():
    
    with open ("livros.txt", "w", encoding="utf-8") as arq:
        for livro in biblioteca['livros']:
            arq.write(livro + "\n")
            
    with open("emprestados.txt", "w", encoding="utf-8") as arq:
        for livro in biblioteca['emprestados']:
            arq.write(livro + "\n")
            
    with open("adicionados.txt", "w", encoding="utf-8") as arq:
        for livro in biblioteca['livrosadd']:
            arq.write(livro + "\n")

def voltar_menu():
    input("\nPara voltar ao menu, pressione ENTER: ")
    limpar_tela()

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
        
        while True:
    
            escolha = input("Digite o nome do livro que deseja cadastrar: ").strip().title()
            
            if not escolha:
                print("Digite um nome válido")
                continue
            
            break
        
        if escolha in biblioteca['livros']:
            print("Livro já cadastrado.")
            continue
        
        else:
            biblioteca['livros'].append(escolha)
            biblioteca['livrosadd'].append(escolha)
            
            if len(biblioteca['livrosadd']) > 10:
                biblioteca['livrosadd'].pop(0)
                
            limpar_tela()
            print("Livro cadastrado com sucesso.\n")
            
        salvar_dados()
        mostrar_livros()
        voltar_menu()
        return
    

def listar_livros():
    limpar_tela()
    
    if not biblioteca['livros']:
        
        print("Não há livros cadastrados.")
        voltar_menu()
        return
    
        
    else:
        print("Livros cadastrados:\n")
        mostrar_livros()
                
        voltar_menu()
        return
    
def emprestar_livro():
    
    limpar_tela()
    
    if not biblioteca['livros']:
        print("Não há livros para emprestar.")
        voltar_menu()
        return
    
    elif len(biblioteca['emprestados']) == len(biblioteca['livros']):
        print("Todos os livros foram emprestados.")
        voltar_menu()
        return
    
    else:
        print("Livros cadastrados:\n")
        mostrar_livros()
        
        while True:
            
            while True:
                
                escolha = input("\nDigite o livro que deseja emprestar: ").strip().title()
                
                if not escolha:
                    print("Digite um nome válido")
                    continue
            
                break

            if escolha in biblioteca['emprestados']:
                print("Livro já emprestado.")
                continue
                
            elif escolha not in biblioteca['livros']:
                limpar_tela()
                print("O livro não está listado.")
                continue
                
            else:
                biblioteca['emprestados'].append(escolha)
                limpar_tela()
                print("Livro emprestado com sucesso.\n")
                
                salvar_dados()
                mostrar_livros()
                voltar_menu()
                return
        
        
def devolver_livro():
    
    limpar_tela()
    
    if not biblioteca['emprestados']:
        print("Não há livros para serem devolvidos.")
        voltar_menu()
        return
        
    else:
        print("Livros emprestados:\n")
        for item in biblioteca['emprestados']:
            print(item)
        
        
        while True:
            
            while True:
                
                escolha = input("\nDigite o livro que deseja devolver: ").strip().title()
            
                if not escolha:
                    print("Digite um nome válido.")
                    continue
                
                break

            if escolha not in biblioteca['emprestados']:
                limpar_tela()
                print("Este livro não foi emprestado.")
                continue
                
            else:
                 biblioteca['emprestados'].remove(escolha)
                 limpar_tela()
                 mostrar_livros()
                 print("Livro devolvido com sucesso.")
             
            salvar_dados()
            voltar_menu()
            return

    
def editar_livro():
    
    limpar_tela()
    
    if not biblioteca['livros']:
        print("Não há livros para serem editados.")
        voltar_menu()
        return
        
    else:
        
        while True:
            
            
            print("Livros cadastrados: \n")
            mostrar_livros()
            
            while True:
                
                escolha = input("\nDigite o livro que deseja editar: ").strip().title()
            
                if not escolha:
                    print("Digite um nome válido.")
                    continue
                
                break

            if escolha not in biblioteca['livros']:
                limpar_tela()
                print("Este livro não está na lista.")
                continue
            
            else:
                
                while True:
                    
                    novo_nome = input("Digite o novo nome: ").strip().title()
                
                    if not novo_nome:
                        print("Digite um nome válido")
                        continue
                    

                    if novo_nome == escolha:
                        print("O novo nome é igual ao atual.")
                        continue
                        
                    elif novo_nome in biblioteca['livros']:
                        print("Já existe um livro com esse nome")
                        continue
                    
                    break
                    
                
            indice = biblioteca['livros'].index(escolha)
            biblioteca['livros'][indice] = novo_nome
                    
                
            if escolha in biblioteca['emprestados']:
                indice = biblioteca['emprestados'].index(escolha)
                biblioteca['emprestados'][indice] = novo_nome
                
                
            limpar_tela()
                
            print("Nome do livro atualizado com sucesso.\n")
            
            salvar_dados()
            mostrar_livros()
            voltar_menu()
            return
        
    
def remover_livro():
    
    limpar_tela()
    
    if not biblioteca['livros']:
        print("Não há livros cadastrados.")
        voltar_menu()
        return
    
    else:
        while True:
            
            print("Livros cadastrados: \n")
            
            mostrar_livros()
            
            while True:
            
                escolha = input("\nDigite o nome do livro que deseja remover: ").strip().title()
                
                if not escolha:
                    print("Digite um nome válido.")
                    continue
                
                break

            if escolha not in biblioteca['livros']:
                limpar_tela()
                print("Este livro não está listado.")
                continue
            
            biblioteca['livros'].remove(escolha)
            
            if escolha in biblioteca['emprestados']:
                biblioteca['emprestados'].remove(escolha)
            
            limpar_tela()
            print("Livro removido com sucesso.")
            
            if not biblioteca['livros']:
                print('\nNão há livros cadastrados.')
                
            else:
                mostrar_livros()
                
            salvar_dados()
            voltar_menu()
            return


def buscar_livro():
    
    limpar_tela()
    
    if not biblioteca['livros']:
        print("Não há livros para serem buscados.")
        voltar_menu()
        return
        
    else:
        print(f"Total de livros cadastrados: {len(biblioteca['livros'])} cadastro(s)\n")
        
        while True:
            busca = input("\nDigite o nome do livro que deseja buscar: ").strip().title()
            
            if not busca:
                
                print("Digite um nome válido.")
                continue
            
            break

        encontrado = False
        
        limpar_tela()
        
        print(f'Resultados para a busca "{busca}":\n')
        
        for livro in biblioteca['livros']:
            if busca in livro:
                print(livro)
                encontrado = True
                
        if not encontrado:
            print("Livro não encontrado.")
            
        voltar_menu()
        return

    
def adicionados():
    
    limpar_tela()
    
    if not biblioteca['livrosadd']:
        print("Nenhum livro foi adicionado.")
        voltar_menu()
        return
        
    else:
        print("Livros adicionados: \n")
        for item in biblioteca['livrosadd'][::-1]:
            print(item)
            
        voltar_menu()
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

carregar_dados()
menu()
