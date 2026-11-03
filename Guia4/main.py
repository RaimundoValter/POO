import os
from src.perguntadiscursiva import PerguntaDiscursiva
from src.llmservice import LLMService

def main():
    print("=== Iniciando Teste do Sistema de Quiz com LLM (Guia 4) ===\n")

    # 1. Verificação da API Key
    if not os.environ.get("GROQ_API_KEY"):
        print("⚠️ AVISO: A variável de ambiente GROQ_API_KEY não foi detectada.")
        print("Defina-a no terminal antes de rodar: set GROQ_API_KEY=sua_chave\n")
        return

    # 2. Criando a pergunta discursiva
    enunciado = "O que é encapsulamento em Programação Orientada a Objetos?"
    gabarito = "É o mecanismo que restringe o acesso direto aos componentes de um objeto, utilizando modificadores de acesso e métodos getters/setters."
    
    pergunta = PerguntaDiscursiva(texto=enunciado, pontuacao=1.0, resposta_correta=gabarito)

    # 3. Simulando a resposta de um aluno
    resposta_estudante = "Encapsulamento serve para esconder os dados de uma classe dentro dela e proteger com private, usando métodos para acessar."

    print(f"Enunciado da Pergunta: {pergunta.texto}")
    print(f"Gabarito Esperado: {pergunta.resposta_correta}")
    print(f"Resposta do Aluno: {resposta_estudante}\n")

    # 4. Chamando o serviço de correção com validação de retorno
    print("Enviando resposta para avaliação da IA...")
    try:
        servico_llm = LLMService()
        resultado = servico_llm.corrigir_resposta(pergunta, resposta_estudante)
        
        # Evita o erro de "too many values to unpack" caso a API falhe e retorne string
        if isinstance(resultado, tuple) and len(resultado) == 2:
            nota, feedback = resultado
            print("\n=== RESULTADO DA AVALIAÇÃO ===")
            print(f"Nota Atribuída: {nota} / {pergunta.pontuacao}")
            print(f"Feedback da IA: {feedback}")
        else:
            print(f"\n❌ O serviço da LLM retornou um aviso/erro: {resultado}")
        
    except Exception as e:
        print(f"\n❌ Erro crítico ao processar a correção pela LLM: {e}")

if __name__ == "__main__":
    main()