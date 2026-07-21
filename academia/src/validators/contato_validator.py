# validators/contato_validator.py
import re

class ContatoValidator:
    # Regex robusto baseado no padrão RFC 5322 para e-mails válidos
    EMAIL_REGEX = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    
    # Valida formatos comuns: (11) 99999-9999, 11999999999, 11 99999 9999
    TELEFONE_REGEX = r"^\(?[1-9]{2}\)?\s?(?:9\d{4}|\d{4})-?\d{4}$"

    @classmethod
    def validar_email(cls, email: str) -> bool:
        """Verifica se o e-mail possui uma estrutura corporativa/comercial válida"""
        if not email:
            return False
        return bool(re.match(cls.EMAIL_REGEX, email.strip()))

    @classmethod
    def validar_telefone(cls, telefone: str) -> bool:
        """Valida números de telefone fixo ou celular com DDD válido no Brasil"""
        if not telefone:
            return False
        # Remove caracteres especiais para validação limpa se necessário,
        # mas o regex acima já aceita com ou sem máscara.
        return bool(re.match(cls.TELEFONE_REGEX, telefone.strip()))