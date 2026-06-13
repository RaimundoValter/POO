from typing import List, Tuple, Dict
from src.pergunta import Pergunta
from src.resposta import Resposta

from src.resposta import Resposta

class RespostaDiscursiva(Resposta):
    def __init__(self, pergunta, texto_resposta: str):
        self.texto_resposta = texto_resposta
        esta_correta = pergunta.validar_resposta(texto_resposta)
        super().__init__(pergunta, esta_correta, 1.0 if esta_correta else 0.0)

    def calcular_pontuacao(self) -> float:
        return 1.0 if self.esta_correta else 0.0