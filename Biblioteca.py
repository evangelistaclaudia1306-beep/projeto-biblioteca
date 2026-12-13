import os 
import json

Arquivo = "biblioteca.json"
livros = [] # Armazena os livros cadastrados durante a execução

# ---------- Manipulação e salvamento de dados em JSON ----------
def carregar_dados():
    """Verifica se o arquivo JSON existe e carrega os livros salvos."""
    if os.path.exists(Arquivo):
        with open(Arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def salvar_dados():
    """Salva a lista atualizada de livros no arquivo JSON."""
    with open(Arquivo, "w", encoding="utf-8") as f:
        json.dump(livros, f, ensure_ascii=False, indent=4)


# ---------- Funções auxiliares ----------
def ler_inteiro(pergunta):
    """Solicita um número inteiro e repete até receber uma entrada válida."""
    while True:
        valor = input(pergunta)
        if valor.isdigit():
            return int(valor)
        print("Digite apenas números.")

def exibir_livro(livro):
    """Exibe os dados de um livro formatados em uma única linha."""
    print(f"{livro['titulo']} | {livro['autor']} | "
          f"{livro['ano']} | Disponível: {livro['disponivel']}")


def buscar_por_titulo(titulo):
    """Busca um livro pelo título exato e retorna seus dados (ou None)."""
    for livro in livros:
        if livro["titulo"].lower() == titulo.lower():
            return livro
    return None


# ---------- Cadastro de livros ----------
def cadastrar_livro():
    """Cadastra um novo livro na lista após validar os dados e salva no arquivo."""
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    if titulo == "" or autor == "":
        print("Título e autor são obrigatórios.")
        return
    ano = ler_inteiro("Ano: ")
    livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "disponivel": "Sim",
    }
    livros.append(livro)
    salvar_dados()
    print("Livro cadastrado com sucesso!")


# ---------- Consulta e busca ----------
def listar_livros():
    """Exibe todos os livros cadastrados no acervo."""
    if not livros:
        print("Nenhum livro cadastrado.")
        return
    for livro in livros:
        exibir_livro(livro)


def buscar_livro():
    """Pesquisa livros por parte do título ou do nome do autor."""
    termo = input("Título ou autor: ").lower()
    encontrou = False
    for livro in livros:
        texto = livro["titulo"] + livro["autor"]
        if termo in texto.lower():
            exibir_livro(livro)
            encontrou = True
    if not encontrou:
        print("Livro não encontrado.")


# ---------- Empréstimo e devolução ----------
def emprestar_livro():
    """Registra o empréstimo de um livro disponível e atualiza o arquivo."""
    livro = buscar_por_titulo(input("Título: "))
    if livro is None:
        print("Livro não encontrado.")
    elif livro["disponivel"] == "Não":
        print("Livro já está emprestado.")
    else:
        livro["disponivel"] = "Não"
        salvar_dados()
        print("Empréstimo realizado!")


def devolver_livro():
    """Registra a devolução de um livro emprestado e atualiza o arquivo."""
    livro = buscar_por_titulo(input("Título: "))
    if livro is None:
        print("Livro não encontrado.")
    elif livro["disponivel"] == "Sim":
        print("Esse livro não estava emprestado.")
    else:
        livro["disponivel"] = "Sim"
        salvar_dados()
        print("Devolução registrada!")


# ---------- Funcionalidades extras ----------
def contador_acervo():
    """Calcula e exibe o total de livros, quantos estão dispoíveis e quantos estão emprestados."""
    total = len(livros)
    disponiveis = 0
    for livro in livros:
        if livro["disponivel"] == "Sim":
            disponiveis += 1
    print("Total:", total)
    print("Disponíveis:", disponiveis)
    print("Emprestados:", total - disponiveis)


def listar_ordenado():
    """Exibe os livros ordenados alfabeticamente por título ou por ano de publicação."""
    opcao = input("(1) Título ou (2) Ano? ")
    if opcao == "1":
        ordenados = sorted(livros, key=lambda l: l["titulo"])
    else:
        ordenados = sorted(livros, key=lambda l: l["ano"])
    for livro in ordenados:
        exibir_livro(livro)


def remover_livro():
    """Remove um livro do acervo pelo título exato e atualiza o arquivo JSON."""
    livro = buscar_por_titulo(input("Título: "))
    if livro is None:
        print("Livro não encontrado.")
        return
    livros.remove(livro)
    salvar_dados()
    print("Livro removido.")



# ---------- Menu principal ----------
def menu():
    """Exibe o menu interativo e direciona para a opção escolhida pelo usuário."""
    while True:
        print("\n=== MINHA BIBLIOTECA ===")
        print("1 Cadastrar | 2 Listar  | 3 Buscar")
        print("4 Emprestar | 5 Devolver | 6 Contador")
        print("7 Ordenar   | 8 Remover  | 0 Sair")
        opcao = input("Opção: ")
        if opcao == "1":
            cadastrar_livro()
        elif opcao == "2":
            listar_livros()
        elif opcao == "3":
            buscar_livro()
        elif opcao == "4":
            emprestar_livro()
        elif opcao == "5":
            devolver_livro()
        elif opcao == "6":
            contador_acervo()
        elif opcao == "7":
            listar_ordenado()
        elif opcao == "8":
            remover_livro()
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida, tente de novo.")


if __name__ == "__main__":
    livros = carregar_dados()  # Carrega os livros salvos no JSON ao iniciar
    menu()