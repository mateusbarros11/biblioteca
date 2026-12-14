# Sistema de Biblioteca em Python

Sistema de gerenciamento de livros executado no terminal. Permite cadastrar, consultar, emprestar, devolver e editar livros, com os dados salvos em arquivos de texto.

## Funcionalidades

- Cadastrar livros, sem duplicidade de nomes
- Listar livros com o status (Disponível ou Emprestado)
- Emprestar e devolver livros
- Editar o nome de um livro
- Remover livros
- Buscar pelo nome completo ou por parte dele
- Consultar os 10 últimos livros adicionados

## Conceitos praticados

- Funções e organização do código
- Listas e dicionários (inclusive um dicionário de funções para o menu)
- Leitura e escrita de arquivos
- Tratamento de exceções (`FileNotFoundError`)
- Validação de entradas do usuário
- Uso do módulo `os` para limpar a tela no Windows, Linux e macOS

## Como executar

É necessário ter o Python 3 instalado. Não há bibliotecas externas.

```bash
python biblioteca.py
```

## Armazenamento dos dados

Os arquivos são criados automaticamente na pasta em que o programa é executado.

| Arquivo | Conteúdo |
|---|---|
| `livros.txt` | Livros cadastrados |
| `emprestados.txt` | Livros emprestados |
| `adicionados.txt` | Últimos livros adicionados |

Ao iniciar, o programa avisa se houver empréstimos duplicados ou de livros que não estão cadastrados.

## Possíveis melhorias

- Armazenar os dados em JSON ou SQLite
- Registrar autor, ano e responsável pelo empréstimo
- Criar testes automatizados

## Autor

Mateus Barros
