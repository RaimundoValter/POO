from src.item import Item


class Livro(Item):
    """
    Representa um livro do acervo. Possui prazo de empréstimo mais longo
    e dados bibliográficos próprios (autor e número de páginas).
    """

    PRAZO_PADRAO_DIAS = 14

    def __init__(self, titulo: str, autor: str, paginas: int, codigo: int = None):
        super().__init__(titulo, codigo)

        if not autor or not autor.strip():
            raise ValueError("O autor não pode ser vazio.")
        if paginas <= 0:
            raise ValueError("O número de páginas deve ser maior que zero.")

        self._autor = autor.strip()
        self._paginas = paginas

    @property
    def autor(self) -> str:
        return self._autor

    @property
    def paginas(self) -> int:
        return self._paginas

    def prazo_emprestimo_dias(self) -> int:
        return self.PRAZO_PADRAO_DIAS

    def descricao_detalhada(self) -> str:
        return f"Livro: {self._titulo} | Autor: {self._autor} | {self._paginas} páginas"