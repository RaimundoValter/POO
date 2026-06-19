from datetime import date
from src import Biblioteca, Usuario, Bibliotecario, Livro, Revista


def montar_biblioteca_exemplo() -> Biblioteca:
    """Cria uma biblioteca com alguns dados de exemplo, para facilitar os testes manuais."""
    biblioteca = Biblioteca("Biblioteca Municipal Aracati")

    biblioteca.adicionar_item(Livro("O Cortiço", "Aluísio Azevedo", 256))
    biblioteca.adicionar_item(Livro("Dom Casmurro", "Machado de Assis", 208))
    biblioteca.adicionar_item(Revista("Superinteressante", edicao=412))

    biblioteca.cadastrar_usuario(Usuario("Maria Silva", "12345678901"))
    biblioteca.cadastrar_bibliotecario(Bibliotecario("João Pedro", "10987654321", "BIB-001"))

    return biblioteca


def exibir_menu() -> None:
    print("\n===== SISTEMA DE GERENCIAMENTO DE BIBLIOTECA =====")
    print("1. Listar acervo")
    print("2. Listar usuários")
    print("3. Cadastrar usuário")
    print("4. Adicionar livro ao acervo")
    print("5. Adicionar revista ao acervo")
    print("6. Realizar empréstimo")
    print("7. Realizar devolução")
    print("8. Listar empréstimos ativos")
    print("9. Listar empréstimos atrasados")
    print("0. Sair")


def listar_acervo(biblioteca: Biblioteca) -> None:
    if not biblioteca.acervo:
        print("O acervo está vazio.")
        return
    for item in biblioteca.acervo:
        print(f"- {item} | {item.descricao_detalhada()}")


def listar_usuarios(biblioteca: Biblioteca) -> None:
    if not biblioteca.usuarios:
        print("Nenhum usuário cadastrado.")
        return
    for usuario in biblioteca.usuarios:
        print(f"- {usuario.apresentar()}")


def cadastrar_usuario(biblioteca: Biblioteca) -> None:
    nome = input("Nome do usuário: ")
    cpf = input("CPF (11 dígitos): ")
    try:
        biblioteca.cadastrar_usuario(Usuario(nome, cpf))
        print("Usuário cadastrado com sucesso!")
    except (ValueError, TypeError) as erro:
        print(f"Erro: {erro}")


def adicionar_livro(biblioteca: Biblioteca) -> None:
    titulo = input("Título do livro: ")
    autor = input("Autor: ")
    try:
        paginas = int(input("Número de páginas: "))
        biblioteca.adicionar_item(Livro(titulo, autor, paginas))
        print("Livro adicionado ao acervo!")
    except (ValueError, TypeError) as erro:
        print(f"Erro: {erro}")


def adicionar_revista(biblioteca: Biblioteca) -> None:
    titulo = input("Título da revista: ")
    try:
        edicao = int(input("Número da edição: "))
        biblioteca.adicionar_item(Revista(titulo, edicao))
        print("Revista adicionada ao acervo!")
    except (ValueError, TypeError) as erro:
        print(f"Erro: {erro}")


def realizar_emprestimo(biblioteca: Biblioteca) -> None:
    cpf = input("CPF do usuário: ")
    try:
        codigo = int(input("Código do item: "))
        emprestimo = biblioteca.realizar_emprestimo(cpf, codigo)
        print(f"Empréstimo realizado! Devolução prevista para {emprestimo.data_devolucao_prevista}.")
    except (ValueError, TypeError, RuntimeError, PermissionError) as erro:
        print(f"Erro: {erro}")


def realizar_devolucao(biblioteca: Biblioteca) -> None:
    cpf = input("CPF do usuário: ")
    try:
        codigo = int(input("Código do item: "))
        biblioteca.realizar_devolucao(cpf, codigo)
        print("Devolução registrada com sucesso!")
    except (ValueError, TypeError, RuntimeError) as erro:
        print(f"Erro: {erro}")


def listar_emprestimos_ativos(biblioteca: Biblioteca) -> None:
    ativos = [e for e in biblioteca.emprestimos if e.esta_ativo]
    if not ativos:
        print("Não há empréstimos ativos.")
        return
    for emprestimo in ativos:
        print(f"- {emprestimo}")


def listar_emprestimos_atrasados(biblioteca: Biblioteca) -> None:
    atrasados = biblioteca.emprestimos_atrasados(date.today())
    if not atrasados:
        print("Não há empréstimos atrasados.")
        return
    for emprestimo in atrasados:
        print(f"- {emprestimo}")


def main():
    biblioteca = montar_biblioteca_exemplo()
    print(f"Sistema iniciado: {biblioteca}")

    acoes = {
        "1": listar_acervo,
        "2": listar_usuarios,
        "3": cadastrar_usuario,
        "4": adicionar_livro,
        "5": adicionar_revista,
        "6": realizar_emprestimo,
        "7": realizar_devolucao,
        "8": listar_emprestimos_ativos,
        "9": listar_emprestimos_atrasados,
    }

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            print("Encerrando o sistema. Até logo!")
            break

        acao = acoes.get(opcao)
        if acao is None:
            print("Opção inválida. Tente novamente.")
            continue

        acao(biblioteca)


if __name__ == "__main__":
    main()