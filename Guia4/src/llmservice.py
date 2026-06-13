from typing import List, Tuple, Dict
import os
from groq import Groq


class LLMService:
    def __init__(self, api_key: str = None, model: str = "llama-3.3-70b-versatile"):
        self.api_key = api_key or os.environ.get("O PRIMEIRO MODO DE TESTE É CONFIGURAR SUA CHAVE API PARA VARIÁVEL LOCAL. A SEGUNDA FORMA É SUBSTITURI TODO ESSE TEXTO ESCRITO AQUI POR SUA CHAVE API") 
        self.model = model
        self._client = Groq(api_key=self.api_key)

    def corrigir_resposta(self, pergunta, resposta_aluno: str) -> dict:
        prompt = self._montar_prompt(pergunta, resposta_aluno)
        resposta_bruta = self._fazer_chamada_api(prompt)
        try:
            import json
            return json.loads(resposta_bruta)
        except Exception as e:
            self._tratar_erro(e)
            return {
                "correta": False,
                "pontuacao": 0.0,
                "feedback": "Não foi possível avaliar a resposta.",
                "explicacao": str(e)
            }

    def _montar_prompt(self, pergunta, resposta_aluno: str) -> str:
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

    def _fazer_chamada_api(self, prompt: str) -> str:
        try:
            completion = self._client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
            )
            return completion.choices[0].message.content
        except Exception as e:
            self._tratar_erro(e)
            return '{"correta": false, "pontuacao": 0.0, "feedback": "Erro na chamada à API.", "explicacao": ""}'

    def _tratar_erro(self, e: Exception) -> None:
        print(f"[LLMService] Erro: {type(e).__name__}: {e}")