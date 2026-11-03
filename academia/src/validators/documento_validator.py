# validators/documento_validator.py
import re

class DocumentoValidator:
    @staticmethod
    def limpar_mascara(documento: str) -> str:
        """Remove qualquer caractere não numérico do documento"""
        return re.sub(r'\D', '', documento)

    @classmethod
    def validar_cpf(cls, cpf: str) -> bool:
        """Validação algorítmica real de CPF (rejeita repetidos e dígitos falsos)"""
        cpf = cls.limpar_mascara(cpf)

        if len(cpf) != 11 or cpf == cpf[0] * 11:
            return False

        # Primeiro dígito verificador
        soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
        resto = (soma * 10) % 11
        digito_1 = 0 if resto == 10 else resto

        if int(cpf[9]) != digito_1:
            return False

        # Segundo dígito verificador
        soma = sum(int(cpf[i]) * (11 - i) for i in range(10))
        resto = (soma * 10) % 11
        digito_2 = 0 if resto == 10 else resto

        return int(cpf[10]) == digito_2

    @classmethod
    def validar_cnpj(cls, cnpj: str) -> bool:
        """Validação algorítmica de CNPJ para Personais PJ e Terceirizados"""
        cnpj = cls.limpar_mascara(cnpj)
        if len(cnpj) != 14 or cnpj == cnpj[0] * 14:
            return False

        def calcular_digito(cnpj_parcial, pesos):
            soma = sum(int(num) * peso for num, peso in zip(cnpj_parcial, pesos))
            resto = soma % 11
            return 0 if resto < 2 else 11 - resto

        pesos_1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        pesos_2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]

        digito_1 = calcular_digito(cnpj[:12], pesos_1)
        digito_2 = calcular_digito(cnpj[:13], pesos_2)

        return int(cnpj[12]) == digito_1 and int(cnpj[13]) == digito_2