from datetime import date, timedelta

from src.item import Item
from src.usuario import Usuario


class Emprestimo:
    """
    Representa o vínculo entre um Usuario e um Item enquanto o
    empréstimo está em vigor. É criado por composição dentro da
    Biblioteca e referenciado também pelo Usuario correspondente.
    """

    def __init__(self, usuario: Usuario, item: Item, data_emprestimo: date = None):
        if not isinstance(usuario, Usuario):
            raise TypeError("O parâmetro 'usuario' deve ser uma instância de Usuario.")
        if not isinstance(item, Item):
            raise TypeError("O parâmetro 'item' deve ser uma instância de Item.")

        self._usuario = usuario
        self._item = item
        self._data_emprestimo = data_emprestimo or date.today()
        self._data_devolucao_prevista = self._data_emprestimo + timedelta(
            days=item.prazo_emprestimo_dias()
        )
        self._data_devolucao_efetiva = None

    @property
    def usuario(self) -> Usuario:
        return self._usuario

    @property
    def item(self) -> Item:
        return self._item

    @property
    def data_emprestimo(self) -> date:
        return self._data_emprestimo

    @property
    def data_devolucao_prevista(self) -> date:
        return self._data_devolucao_prevista

    @property
    def data_devolucao_efetiva(self) -> date:
        return self._data_devolucao_efetiva

    @property
    def esta_ativo(self) -> bool:
        return self._data_devolucao_efetiva is None

    def esta_atrasado(self, data_referencia: date = None) -> bool:
        if not self.esta_ativo:
            return False
        data_referencia = data_referencia or date.today()
        return data_referencia > self._data_devolucao_prevista

    def finalizar(self, data_devolucao: date = None) -> None:
        if not self.esta_ativo:
            raise RuntimeError("Este empréstimo já foi finalizado.")
        self._data_devolucao_efetiva = data_devolucao or date.today()

    def __str__(self) -> str:
        status = "Ativo" if self.esta_ativo else "Finalizado"
        return (
            f"Empréstimo de '{self._item.titulo}' para {self._usuario.nome} "
            f"(previsto: {self._data_devolucao_prevista.isoformat()}, status: {status})"
        )