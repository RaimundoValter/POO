from datetime import date
from src.bibliotecario import Bibliotecario
from src.emprestimo import Emprestimo
from src.item import Item
from src.usuario import Usuario


class Biblioteca:
    """
    Classe central do sistema. Mantém o acervo de itens, os usuários
    cadastrados e o histórico de empréstimos, coordenando as regras de
    negócio entre eles por meio de composição.
    """

    def __init__(self, nome: str):
        if not nome or not nome.strip():
            raise ValueError("O nome da biblioteca não pode ser vazio.")

        self._nome = nome.strip()
        self._acervo = []          # composição: Biblioteca possui Itens
        self._usuarios = []        # composição: Biblioteca possui Usuarios
        self._bibliotecarios = []  # composição: Biblioteca possui Bibliotecarios
        self._emprestimos = []     # composição: Biblioteca possui Emprestimos

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def acervo(self) -> list:
        return list(self._acervo)

    @property
    def usuarios(self) -> list:
        return list(self._usuarios)

    @property
    def emprestimos(self) -> list:
        return list(self._emprestimos)

    # ---------- Cadastro ----------

    def adicionar_item(self, item: Item) -> None:
        if not isinstance(item, Item):
            raise TypeError("Apenas instâncias de Item podem ser adicionadas ao acervo.")
        self._acervo.append(item)

    def cadastrar_usuario(self, usuario: Usuario) -> None:
        if not isinstance(usuario, Usuario):
            raise TypeError("Apenas instâncias de Usuario podem ser cadastradas.")
        if usuario in self._usuarios:
            raise ValueError(f"Usuário com CPF {usuario.cpf} já está cadastrado.")
        self._usuarios.append(usuario)

    def cadastrar_bibliotecario(self, bibliotecario: Bibliotecario) -> None:
        if not isinstance(bibliotecario, Bibliotecario):
            raise TypeError("Apenas instâncias de Bibliotecario podem ser cadastradas.")
        self._bibliotecarios.append(bibliotecario)

    # ---------- Consulta ----------

    def buscar_item_por_codigo(self, codigo: int) -> Item:
        for item in self._acervo:
            if item.codigo == codigo:
                return item
        raise ValueError(f"Nenhum item encontrado com o código {codigo}.")

    def buscar_usuario_por_cpf(self, cpf: str) -> Usuario:
        for usuario in self._usuarios:
            if usuario.cpf == cpf:
                return usuario
        raise ValueError(f"Nenhum usuário encontrado com o CPF {cpf}.")

    def itens_disponiveis(self) -> list:
        return [item for item in self._acervo if item.disponivel]

    def emprestimos_atrasados(self, data_referencia: date = None) -> list:
        return [
            emp for emp in self._emprestimos
            if emp.esta_atrasado(data_referencia)
        ]

    # ---------- Regras de negócio ----------

    def realizar_emprestimo(self, cpf_usuario: str, codigo_item: int) -> Emprestimo:
        usuario = self.buscar_usuario_por_cpf(cpf_usuario)
        item = self.buscar_item_por_codigo(codigo_item)

        if not item.disponivel:
            raise RuntimeError(f"O item '{item.titulo}' não está disponível para empréstimo.")
        if not usuario.pode_retirar():
            raise PermissionError(
                f"{usuario.nome} já atingiu o limite de {usuario.limite_emprestimos} empréstimos."
            )

        emprestimo = Emprestimo(usuario, item)
        item.marcar_como_emprestado()
        usuario.registrar_emprestimo(emprestimo)
        self._emprestimos.append(emprestimo)

        return emprestimo

    def realizar_devolucao(self, cpf_usuario: str, codigo_item: int) -> Emprestimo:
        usuario = self.buscar_usuario_por_cpf(cpf_usuario)
        item = self.buscar_item_por_codigo(codigo_item)

        emprestimo = next(
            (
                emp for emp in self._emprestimos
                if emp.esta_ativo and emp.usuario == usuario and emp.item.codigo == item.codigo
            ),
            None,
        )

        if emprestimo is None:
            raise ValueError(
                f"Não há empréstimo ativo do item '{item.titulo}' para {usuario.nome}."
            )

        emprestimo.finalizar()
        item.marcar_como_devolvido()
        usuario.registrar_devolucao(emprestimo)

        return emprestimo

    def __str__(self) -> str:
        return (
            f"Biblioteca '{self._nome}' | Acervo: {len(self._acervo)} itens | "
            f"Usuários: {len(self._usuarios)} | Empréstimos ativos: "
            f"{sum(1 for e in self._emprestimos if e.esta_ativo)}"
        )
