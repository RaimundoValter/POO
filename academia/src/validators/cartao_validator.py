from datetime import datetime
import re


class CartaoValidator:
    @classmethod
    def validar_numero_luhn(cls, numero_cartao: str) -> bool:
        numero = re.sub(r"\D", "", numero_cartao)

        if len(numero) < 13 or len(numero) > 19:
            return False

        soma = 0
        dobrar = False

        for digito in reversed(numero):
            n = int(digito)

            if dobrar:
                n *= 2
                if n > 9:
                    n -= 9

            soma += n
            dobrar = not dobrar

        return soma % 10 == 0

    @classmethod
    def validar_validade(cls, mes: int, ano: int) -> bool:
        if not (1 <= mes <= 12):
            return False

        if ano < 100:
            ano += 2000

        data_atual = datetime.now()

        if ano < data_atual.year:
            return False

        if ano == data_atual.year and mes < data_atual.month:
            return False

        return True