from typing import Dict
from llmservice import LLMService
from perguntadiscursiva import PerguntaDiscursiva


class Correcao:
    def corrigir_discursiva(self, pergunta: PerguntaDiscursiva, resposta_aluno: str, service: LLMService = None) -> Dict:
        if service is None:
            service = LLMService()
        return service.corrigir_resposta(pergunta, resposta_aluno)

    def criar_prompt_correcao(self, pergunta: PerguntaDiscursiva, resposta_aluno: str) -> str:
        if pergunta is None:
            return ""

        return (
            "Você é um corretor de respostas para perguntas discursivas. "
            "Avalie a resposta do aluno e responda em JSON.\n"
            f"Pergunta: {getattr(pergunta, '_Pergunta__texto', None) or getattr(pergunta, 'texto', None) or ''}\n"
            f"Resposta esperada: {getattr(pergunta, 'resposta_esperada', None) or ''}\n"
            f"Resposta do aluno: {resposta_aluno}\n"
            f"Explicacao geral: {pergunta.get_explicacao() or ''}\n"
        )