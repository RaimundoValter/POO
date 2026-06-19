from src.item import Item


class Revista(Item):
    """
    Representa uma revista do acervo. Possui prazo de empréstimo mais
    curto que o livro, refletindo seu caráter de publicação periódica.
    """

    PRAZO_PADRAO_DIAS = 7

    def __init__(self, titulo: str, edicao: int, codigo: int = None):
        super().__init__(titulo, codigo)

        if edicao <= 0:
            raise ValueError("O número da edição deve ser maior que zero.")

        self._edicao = edicao

    @property
    def edicao(self) -> int:
        return self._edicao

    def prazo_emprestimo_dias(self) -> int:
        return self.PRAZO_PADRAO_DIAS

    def descricao_detalhada(self) -> str:
        return f"Revista: {self._titulo} | Edição: {self._edicao}"