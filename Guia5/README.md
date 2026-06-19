# Guia 5 — Sistema de Gerenciamento de Biblioteca

## 1. Diagrama UML

### Diagrama de Classes Principal

O diagrama abaixo foi adaptado a partir do modelo de exemplo (Cliente/Conta) para o domínio de biblioteca: `Pessoa` e `Item` são as classes abstratas que concentram o comportamento comum, `Usuario`/`Bibliotecario` e `Livro`/`Revista` são suas especializações, e `Biblioteca` e `Emprestimo` representam a composição que orquestra o sistema.

```mermaid
classDiagram
    class Pessoa {
        <<abstract>>
        -nome: str
        -cpf: str
        +__init__(nome, cpf)
        +apresentar() str
        +__str__() str
    }
    class Usuario {
        -limite_emprestimos: int
        -emprestimos_ativos: list
        +pode_retirar() bool
        +registrar_emprestimo(emprestimo)
        +registrar_devolucao(emprestimo)
        +apresentar() str
    }
    class Bibliotecario {
        -matricula: str
        +apresentar() str
    }

    class Item {
        <<abstract>>
        -titulo: str
        -codigo: int
        -disponivel: bool
        +marcar_como_emprestado()
        +marcar_como_devolvido()
        +prazo_emprestimo_dias() int
        +descricao_detalhada() str
    }
    class Livro {
        -autor: str
        -paginas: int
        +prazo_emprestimo_dias() int
        +descricao_detalhada() str
    }
    class Revista {
        -edicao: int
        +prazo_emprestimo_dias() int
        +descricao_detalhada() str
    }

    class Emprestimo {
        -data_emprestimo: date
        -data_devolucao_prevista: date
        -data_devolucao_efetiva: date
        +esta_ativo() bool
        +esta_atrasado(data) bool
        +finalizar(data)
    }

    class Biblioteca {
        -nome: str
        +adicionar_item(item)
        +cadastrar_usuario(usuario)
        +realizar_emprestimo(cpf, codigo) Emprestimo
        +realizar_devolucao(cpf, codigo) Emprestimo
        +itens_disponiveis() list
        +emprestimos_atrasados() list
    }

    Pessoa <|-- Usuario
    Pessoa <|-- Bibliotecario
    Item <|-- Livro
    Item <|-- Revista

    Usuario "1" --> "0..*" Emprestimo : possui
    Emprestimo "1" --> "1" Item : refere-se a

    Biblioteca "1" *-- "0..*" Item : acervo
    Biblioteca "1" *-- "0..*" Usuario : usuários
    Biblioteca "1" *-- "0..*" Bibliotecario : equipe
    Biblioteca "1" *-- "0..*" Emprestimo : histórico
```

### Justificativa das alterações em relação ao diagrama de exemplo

- **Hierarquia dupla:** o domínio bancário tinha apenas uma hierarquia (`Conta`). Aqui foram criadas duas hierarquias de herança — `Pessoa` (→ `Usuario`, `Bibliotecario`) e `Item` (→ `Livro`, `Revista`) — para exercitar herança e polimorfismo em mais de um eixo do sistema.
- **Composição explícita:** a classe `Biblioteca` foi adicionada como agregadora central (não existia equivalente direto no exemplo), demonstrando composição com múltiplas classes (`Item`, `Usuario`, `Bibliotecario`, `Emprestimo`).
- **Classe de associação:** `Emprestimo` substitui o papel que `transferir()` cumpria na `Conta` do exemplo — em vez de um método, o vínculo "usuário pegou um item emprestado" virou uma classe própria, permitindo guardar datas e status sem inflar `Usuario` ou `Item`.
- **Polimorfismo de regra de negócio:** `prazo_emprestimo_dias()` é abstrato em `Item` e implementado de forma diferente em `Livro` (14 dias) e `Revista` (7 dias), papel análogo ao que `depositar`/`sacar` cumpriam em `Conta`/`ContaCorrente`/`ContaPoupanca`.

---

## 2. Descreva as Classes

- **Pessoa** *(abstrata)*: define o contrato comum entre qualquer pessoa do sistema (nome, CPF, validações e o método abstrato `apresentar()`).
- **Usuario**: herda de `Pessoa`. Pode retirar itens por empréstimo até um limite configurável; mantém a lista de seus empréstimos ativos (composição).
- **Bibliotecario**: herda de `Pessoa`. Representa o funcionário responsável pela operação do sistema; possui matrícula própria.
- **Item** *(abstrata)*: define o contrato comum entre qualquer item do acervo (título, código único, disponibilidade) e exige que cada subclasse implemente seu próprio prazo de empréstimo e descrição detalhada.
- **Livro**: herda de `Item`. Possui autor, número de páginas e prazo de devolução de 14 dias.
- **Revista**: herda de `Item`. Possui número de edição e prazo de devolução de 7 dias.
- **Emprestimo**: representa o vínculo (composição) entre um `Usuario` e um `Item` durante o período de retirada; calcula a data prevista de devolução automaticamente a partir do prazo do item, e sabe informar se está ativo ou atrasado.
- **Biblioteca**: classe central do sistema. Por composição, mantém o acervo de itens, os usuários, os bibliotecários e o histórico de empréstimos, além de implementar as regras de negócio (`realizar_emprestimo`, `realizar_devolucao`, buscas e consultas).

---

## 3. Esquema de Pastas

```bash
Guia5/
├── src/
│   ├── __init__.py
│   ├── pessoa.py
│   ├── usuario.py
│   ├── bibliotecario.py
│   ├── item.py
│   ├── livro.py
│   ├── revista.py
│   ├── emprestimo.py
│   └── biblioteca.py
├── main.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 4. Preparando o Ambiente

### 1. Criar venv

Na pasta do projeto `..\Guia5>` executar o comando:

```bash
python -m venv .venv
```

### 2. Ativar ambiente

#### Windows

Na pasta do projeto `..\Guia5>` executar o comando:

```bash
.\.venv\Scripts\activate
```

### 3. Instalar dependências

Na pasta do projeto `..\Guia5>` executar o comando:

```bash
pip install -r requirements.txt
```

### 4. Execução

Na pasta do projeto `..\Guia5>` executar o comando:

```bash
python main.py
```

Na tela que abrir, o sistema já inicia com alguns dados de exemplo (2 livros, 1 revista e 1 usuária cadastrados) e você poderá interagir através de um menu numérico no terminal, podendo:

1. **Listar acervo** — vê todos os livros e revistas cadastrados, com status de disponibilidade.
2. **Listar usuários** — vê os usuários cadastrados e quantos empréstimos ativos cada um possui.
3. **Cadastrar usuário** — informa nome e CPF (11 dígitos) para criar um novo usuário.
4. **Adicionar livro ao acervo** — informa título, autor e número de páginas.
5. **Adicionar revista ao acervo** — informa título e número da edição.
6. **Realizar empréstimo** — informa o CPF do usuário e o código do item; o sistema calcula automaticamente a data prevista de devolução.
7. **Realizar devolução** — informa o CPF do usuário e o código do item para finalizar o empréstimo.
8. **Listar empréstimos ativos** — mostra todos os empréstimos em andamento.
9. **Listar empréstimos atrasados** — mostra apenas os empréstimos cuja data prevista de devolução já passou.
0. **Sair** — encerra o programa.