from typing import List, Tuple, Dict
from src.resposta import Resposta

class RespostaObjetiva(Resposta):
    def __init__(self, pergunta, indice_escolhido: int):
        self.indice_escolhido = indice_escolhido
        self.alternativa_selecionada = pergunta.alternativas[indice_escolhido]
        esta_correta = pergunta.validar_resposta(indice_escolhido)
        super().__init__(pergunta, esta_correta, 1.0 if esta_correta else 0.0)

    def calcular_pontuacao(self) -> float:
        return 1.0 if self.esta_correta else 0.0