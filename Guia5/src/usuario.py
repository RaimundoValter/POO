from src.pessoa import Pessoa


class Usuario(Pessoa):
    """
    Representa um usuário da biblioteca, capaz de retirar itens por
    empréstimo, respeitando um limite máximo simultâneo.
    """

    LIMITE_EMPRESTIMOS_PADRAO = 3

    def __init__(self, nome: str, cpf: str, limite_emprestimos: int = LIMITE_EMPRESTIMOS_PADRAO):
        super().__init__(nome, cpf)

        if limite_emprestimos <= 0:
            raise ValueError("O limite de empréstimos deve ser maior que zero.")

        self._limite_emprestimos = limite_emprestimos
        self._emprestimos_ativos = []  # composição: Usuario possui Emprestimos

    @property
    def limite_emprestimos(self) -> int:
        return self._limite_emprestimos

    @property
    def emprestimos_ativos(self) -> list:
        return list(self._emprestimos_ativos)

    def pode_retirar(self) -> bool:
        return len(self._emprestimos_ativos) < self._limite_emprestimos

    def registrar_emprestimo(self, emprestimo) -> None:
        if not self.pode_retirar():
            raise PermissionError(
                f"{self._nome} já atingiu o limite de {self._limite_emprestimos} empréstimos."
            )
        self._emprestimos_ativos.append(emprestimo)

    def registrar_devolucao(self, emprestimo) -> None:
        if emprestimo in self._emprestimos_ativos:
            self._emprestimos_ativos.remove(emprestimo)

    def apresentar(self) -> str:
        return f"Usuário: {self._nome} | Empréstimos ativos: {len(self._emprestimos_ativos)}/{self._limite_emprestimos}"