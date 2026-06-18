from typing import Dict
from perguntadiscursiva import PerguntaDiscursiva
from perguntadiscursiva import PerguntaDiscursiva
from groq import Groq

class LLMService:
    def __init__(self, api_key: str = None, model: str = "llama3-70b-8192"):
        self.__api_key = api_key
        self.__model = model
        self.__base_url

    def corrigir_resposta(self, pergunta: PerguntaDiscursiva, resposta_aluno: str) -> Dict:
        if pergunta is None or resposta_aluno is None:
            return {"correta": False, "pontuacao": 0.0, "feedback": "Resposta inválida.", "explicacao": ""}

        if pergunta.validar_resposta(resposta_aluno):
            return {"correta": True, "pontuacao": 1.0, "feedback": "Resposta correta.", "explicacao": pergunta.get_explicacao() or ""}

        prompt = (
            "Você é um corretor de respostas para perguntas discursivas. "
            "Responda apenas em JSON com as chaves correta, pontuacao, feedback e explicacao.\n"
            f"Pergunta: {getattr(pergunta, '_Pergunta__texto', None) or getattr(pergunta, 'texto', None) or ''}\n"
            f"Resposta esperada: {getattr(pergunta, 'resposta_esperada', None) or ''}\n"
            f"Resposta do aluno: {resposta_aluno}\n"
            f"Explicacao geral: {pergunta.get_explicacao() or ''}\n"
        )
        resposta_api = self._fazer_chamada_api(prompt)

        if not resposta_api:
            return {"correta": False, "pontuacao": 0.0, "feedback": "Falha na correção automática.", "explicacao": pergunta.get_explicacao() or ""}

        
    def _fazer_chamada_api(self, prompt: str) -> str:
        if not self.__api_key:
            return ""

        try:
            llm = Groq(api_key=self.__api_key)
            completion = llm.chat.completions.create(
                model=self.__model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
            )
            return getattr(completion.choices[0].message, "content", "")
        except Exception as e:
            self._tratar_erro(e)
            return ""

    def _tratar_erro(self, e: Exception) -> None:
        print(e)
