from src.perguntadiscursiva import PerguntaDiscursiva
from src.correcao import Correcao

def main():
    perguntas_e_respostas = [
        (PerguntaDiscursiva("O que é POO?", resposta_esperada="Programação Orientada a Objetos"), "Programação Orientada a Objetos"),
        (PerguntaDiscursiva("O que é POO?", resposta_esperada="Programação Orientada a Objetos"), "Banco de dados"),
        (PerguntaDiscursiva("O que significa CPU?", resposta_esperada="Central Processing Unit"), "Central Processing Unit"),
        (PerguntaDiscursiva("O que significa CPU?", resposta_esperada="Central Processing Unit"), "Memória RAM"),
        (PerguntaDiscursiva("Explique encapsulamento."), "É quando escondemos os detalhes internos de uma classe."),
        (PerguntaDiscursiva("Explique herança."), "É quando uma classe filha herda atributos e métodos da classe mãe."),
        (PerguntaDiscursiva("Sigla CPU", resposta_esperada="Central Processing Unit"), "Central Processing Unit"),
    ]

    for i, (pergunta, resposta_aluno) in enumerate(perguntas_e_respostas, 1):
        print(f"=== Pergunta {i} ===")
        print(f"Pergunta:  {pergunta.texto}")
        print(f"Resposta:  {resposta_aluno}")

        resultado = Correcao.corrigir_discursiva(pergunta, resposta_aluno)

        print(f"Correta:   {resultado['correta']}")
        print(f"Pontuação: {resultado['pontuacao']}")
        print(f"Feedback:  {resultado['feedback']}")
        print(f"Explicação:{resultado['explicacao']}")
        print()

if __name__ == "__main__":
    main()