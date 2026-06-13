from src.llmservice import LLMService

class Correcao:

    @staticmethod
    def corrigir_discursiva(pergunta, resposta_aluno: str, service: LLMService = None) -> dict:
        if service is None:
            service = LLMService()
        return service.corrigir_resposta(pergunta, resposta_aluno)

    @staticmethod
    def criar_prompt_correcao(pergunta, resposta_aluno: str) -> str:
        esperada = getattr(pergunta, 'resposta_esperada', None)
        partes = [
            "Você é um corretor de questões discursivas.",
            f"Pergunta: {pergunta.texto}",
            f"Resposta do aluno: {resposta_aluno}",
        ]
        if esperada:
            partes.append(f"Resposta esperada: {esperada}")
        partes.append(
            'Avalie a resposta e retorne APENAS um JSON válido com as chaves: '
            '"correta" (bool), "pontuacao" (float entre 0.0 e 1.0), '
            '"feedback" (str) e "explicacao" (str). Sem texto adicional.'
        )
        return "\n".join(partes)