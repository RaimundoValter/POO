from abc import ABC, abstractmethod


class Item(ABC):
    """
    Classe abstrata que representa qualquer item do acervo da biblioteca.

    Define o contrato comum entre Livro e Revista, incluindo o controle
    de disponibilidade e a regra polimórfica de prazo de devolução, que
    cada subclasse deve implementar de acordo com sua própria natureza.
    """

    _proximo_codigo = 1  # atributo de classe: gera códigos únicos sequenciais

    def __init__(self, titulo: str, codigo: int = None):
        if not titulo or not titulo.strip():
            raise ValueError("O título não pode ser vazio.")

        self._titulo = titulo.strip()
        self._disponivel = True

        if codigo is None:
            self._codigo = Item._proximo_codigo
            Item._proximo_codigo += 1
        else:
            self._codigo = codigo

    @property
    def titulo(self) -> str:
        return self._titulo

    @property
    def codigo(self) -> int:
        return self._codigo

    @property
    def disponivel(self) -> bool:
        return self._disponivel

    def marcar_como_emprestado(self) -> None:
        if not self._disponivel:
            raise RuntimeError(f"O item '{self._titulo}' já está emprestado.")
        self._disponivel = False

    def marcar_como_devolvido(self) -> None:
        self._disponivel = True

    @abstractmethod
    def prazo_emprestimo_dias(self) -> int:
        """Cada tipo de item define seu próprio prazo padrão de devolução."""
        raise NotImplementedError

    @abstractmethod
    def descricao_detalhada(self) -> str:
        """Cada tipo de item descreve seus próprios detalhes específicos."""
        raise NotImplementedError

    def __str__(self) -> str:
        status = "Disponível" if self._disponivel else "Emprestado"
        return f"[{self._codigo}] {self._titulo} ({status})"
