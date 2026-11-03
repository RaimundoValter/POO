import json
import os
import sys
from datetime import datetime

# Garante que as importações funcionem independente de onde o script seja executado
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.database import SessionLocal, engine, Base
from src.aluno import Aluno
from src.funcionario import Funcionario
from src.personal import Personal
from src.terceirizados import Terceirizado

def migrar_dados():
    # 1. Garante que as tabelas existem no banco de dados
    print("🛠️ Criando tabelas no banco de dados relacional...")
    Base.metadata.create_all(bind=engine)
    
    arquivo_json = "fittrack_database.json"
    if not os.path.exists(arquivo_json):
        print(f"❌ Arquivo {arquivo_json} não encontrado. Certifique-se de que ele está na raiz do projeto.")
        return

    print(f"📖 Lendo dados de {arquivo_json}...")
    with open(arquivo_json, "r", encoding="utf-8") as f:
        dados = json.load(f)

    # Inicializa a sessão com o banco de dados
    db = SessionLocal()

    try:
        # 2. Migrando Alunos
        print("\n👥 Migrando Alunos...")
        for a in dados.get("alunos", []):
            # Validação simples para não duplicar se rodar o script duas vezes
            existe = db.query(Aluno).filter(Aluno.cpf == a["cpf"]).first()
            if not existe:
                aluno_db = Aluno(
                    nome=a["nome"], idade=a["idade"], genero=a["genero"], email=a["email"],
                    contato=a["contato"], endereco=a["endereco"], cpf=a["cpf"], tipo_aluno=a["tipo_aluno"],
                    personal_vinculado=a["personal_vinculado"], autorizacao_responsavel=a["autorizacao_responsavel"],
                    nome_responsavel=a["nome_responsavel"], contato_responsavel=a["contato_responsavel"],
                    nome_social=a["nome_social"], necessidades_especiais=a["necessidades_especiais"],
                    forma_pagamento=a["forma_pagamento"], auto_declaracao_saude=a["auto_declaracao_saude"],
                    objetivo=a["objetivo"], plano=a["plano"], numero_cartao=a["numero_cartao"],
                    titular_cartao=a["titular_cartao"], validade_cartao=a["validade_cartao"],
                    cvv=a["cvv"], dia_vencimento=a["dia_vencimento"], foto=a["foto"],
                    status=a["status"], infracoes=a["infracoes"], _matricula_gerada=a["_matricula_gerada"]
                )
                db.add(aluno_db)
                print(f"  -> Aluno {a['nome']} adicionado.")

        # 3. Migrando Funcionários
        print("\n💼 Migrando Funcionários...")
        for f_data in dados.get("funcionarios", []):
            existe = db.query(Funcionario).filter(Funcionario.cpf == f_data["cpf"]).first()
            if not existe:
                func_db = Funcionario(
                    nome=f_data["nome"], idade=f_data["idade"], genero=f_data["genero"], email=f_data["email"],
                    contato=f_data["contato"], endereco=f_data["endereco"], cpf=f_data["cpf"], cargo=f_data["cargo"],
                    salario_base=f_data["salario_base"], ctps=f_data["ctps"], tipo_contrato=f_data["tipo_contrato"],
                    data_admissao=f_data["data_admissao"], horario_entrada=f_data["horario_entrada"],
                    horario_saida=f_data["horario_saida"], banco=f_data["banco"], agencia=f_data["agencia"],
                    conta=f_data["conta"], nome_responsavel=f_data["nome_responsavel"],
                    contato_responsavel=f_data["contato_responsavel"], curso_estagio=f_data.get("curso_estagio"),
                    escola_estagio=f_data.get("escola_estagio"], foto=f_data["foto"],
                    _infracoes_func=f_data["_infracoes_func"], _matricula_gerada=f_data["_matricula_gerada"]
                )
                db.add(func_db)
                print(f"  -> Funcionário {f_data['nome']} adicionado.")

        # 4. Migrando Personais
        print("\n🏋️ Migrando Personais...")
        for p in dados.get("personais", []):
            existe = db.query(Personal).filter(Personal.cpf == p["cpf"]).first()
            if not existe:
                personal_db = Personal(
                    nome=p["nome"], idade=p["idade"], genero=p["genero"], email=p["email"], contato=p["contato"],
                    endereco=p["endereco"], cpf=p["cpf"], especialidade=p["especialidade"], valor=p["valor"],
                    cref=p["cref"], banco=p["banco"], agencia=p["agencia"], conta=p["conta"],
                    taxa_academia=p["taxa_academia"], nome_social=p["nome_social"], foto=p["foto"],
                    cnpj=p.get("cnpj", ""), _matricula_gerada=p["_matricula_gerada"]
                )
                db.add(personal_db)
                print(f"  -> Personal {p['nome']} adicionado.")

        # 5. Migrando Prestadores/Terceirizados
        print("\n🚚 Migrando Prestadores de Serviço...")
        for t in dados.get("prestadores", []):
            existe = db.query(Terceirizado).filter(Terceirizado.cpf == t["cpf"]).first()
            if not existe:
                prestador_db = Terceirizado(
                    nome=t["nome"], idade=t["idade"], genero=t["genero"], email=t["email"], contato=t["contato"],
                    endereco=t["endereco"], cpf=t["cpf"], regime=t["regime"], servico=t["servico"],
                    valor_custo=t["valor_custo"], data_inicio=t["data_inicio"], data_fim=t["data_fim"],
                    banco=t["banco"], agencia=t["agencia"], conta=t["conta"], empresa=t["empresa"],
                    foto=t["foto"], _matricula_gerada=t["_matricula_gerada"]
                )
                db.add(prestador_db)
                print(f"  -> Prestador {t['nome']} adicionado.")

        # 6. Salva todas as alterações definitivamente no SQL
        db.commit()
        print("\n🚀 PARABÉNS! Todos os dados legados do JSON foram migrados com sucesso para o Banco de Dados SQL!")

    except Exception as e:
        db.rollback()
        print(f"\n❌ Ocorreu um erro durante a migração. O banco foi restaurado ao estado original. Erro: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    migrar_dados()