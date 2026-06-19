from abc import ABC, abstractmethod


class Pessoa(ABC):
    """
    Classe abstrata que representa uma pessoa cadastrada no sistema.

    Define o contrato comum entre Usuario e Bibliotecario, centralizando
    os atributos básicos (nome e CPF) e exigindo que toda subclasse
    implemente seu próprio método de apresentação.
    """

    def __init__(self, nome: str, cpf: str):
        if not nome or not nome.strip():
            raise ValueError("O nome não pode ser vazio.")
        if not cpf or len(cpf.strip()) != 11 or not cpf.strip().isdigit():
            raise ValueError("O CPF deve conter exatamente 11 dígitos numéricos.")

        self._nome = nome.strip()
        self._cpf = cpf.strip()

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def cpf(self) -> str:
        return self._cpf

    @abstractmethod
    def apresentar(self) -> str:
        """Cada tipo de pessoa deve descrever seu papel no sistema."""
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self._nome} (CPF: {self._cpf})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Pessoa):
            return NotImplemented
        return self._cpf == other._cpf

    def __hash__(self) -> int:
        return hash(self._cpf)