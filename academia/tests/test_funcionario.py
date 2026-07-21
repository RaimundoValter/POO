import unittest
from src.funcionario import Funcionario

class TestFuncionario(unittest.TestCase):

    def test_cadastro_clt_valido(self):
        func = Funcionario(
            nome="Carlos Silva",
            idade=30,
            genero="M",
            email="carlos@email.com",
            contato="1234",
            endereco="Rua 1",
            CPF="123",
            cargo="Instrutor",
            carteira_trabalho="456",
            tipo_contrato="CLT",
            data_contratacao="2026-01-01",
            horario_entrada="08:00",
            horario_saida="17:00",
            banco="Banco do Brasil",
            agencia="0001",
            conta="12345",
            salario_base=1500.0
        )
        self.assertEqual(func.nome, "Carlos Silva")
        self.assertEqual(func.salario_base, 1500.0)

    def test_cadastro_estagiario_e_promocao(self):
        func = Funcionario(
            nome="Ana Souza",
            idade=20,
            genero="F",
            email="ana@email.com",
            contato="5678",
            endereco="Rua 2",
            CPF="456",
            cargo="Estagiário",
            carteira_trabalho="789",
            tipo_contrato="Estágio",
            data_contratacao="2026-01-01",
            horario_entrada="08:00",
            horario_saida="12:00",
            banco="Itaú",
            agencia="0002",
            conta="67890",
            salario_base=800.0
        )
        self.assertEqual(func.nome, "Ana Souza")
        self.assertEqual(func.salario_base, 800.0)

if __name__ == '__main__':
    unittest.main()
    #python -m unittest discover -s tests