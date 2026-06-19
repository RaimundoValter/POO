from src.pessoa import Pessoa

class Bibliotecario(Pessoa):
    """
    Representa um funcionário responsável por operar o acervo: cadastrar
    itens, registrar empréstimos e devoluções dentro da biblioteca.
    """

    def __init__(self, nome: str, cpf: str, matricula: str):
        super().__init__(nome, cpf)

        if not matricula or not matricula.strip():
            raise ValueError("A matrícula não pode ser vazia.")

        self._matricula = matricula.strip()

    @property
    def matricula(self) -> str:
        return self._matricula

    def apresentar(self) -> str:
        return f"Bibliotecário: {self._nome} | Matrícula: {self._matricula}"
