import os
import sys
import inspect
import random
import json
from datetime import datetime
import hashlib

USUARIOS_SISTEMA = {
    "admin@fittrack.com": {
        "senha": hashlib.sha256("Admin@2026".encode()).hexdigest(),
        "cargo": "Dono",
        "nome": "Administrador Master"
    }
}

def realizar_login():
    """Tela de login obrigatória antes de abrir o menu principal"""
    print("\n" + "="*40)
    print("      SISTEMA FITTRACK - LOGIN      ")
    print("="*40)
    
    tentativas = 3
    while tentativas > 0:
        email = input("E-mail: ").strip().lower()
        senha = input("Senha: ").strip()
        
        # Transforma a senha digitada em Hash para comparar com segurança
        senha_hash = hashlib.sha256(senha.encode()).hexdigest()
        
        user = USUARIOS_SISTEMA.get(email)
        
        if user and user["senha"] == senha_hash:
            print(f"\n✅ Login bem-sucedido! Bem-vindo(a), {user['nome']} ({user['cargo']}).")
            return user  # Retorna os dados do usuário logado
        else:
            tentativas -= 1
            print(f"❌ E-mail ou senha incorretos. Tentativas restantes: {tentativas}")
            print("-" * 40)
            
    print("\n🚨 Número de tentativas excedido! Sistema bloqueado por segurança.")
    exit()

raiz_projeto = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
if raiz_projeto not in sys.path:
    sys.path.insert(0, raiz_projeto)

try:
    from config.database import engine, Base
except ModuleNotFoundError:
    from src.config.database import engine, Base

from src.aluno import Aluno
from src.funcionario import Funcionario  
from src.personal import Personal
from src.terceirizados import Terceirizado
from src.validators.documento_validator import DocumentoValidator
from src.validators.contato_validator import ContatoValidator
from src.validators.cartao_validator import CartaoValidator

try:
    from src.RH import RH
except ImportError:
    from src.src.RH import RH

def inicializar_banco_de_dados():
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        print(f"[ERRO BANCO] Não foi possível estruturar as tabelas relacionais: {e}", file=sys.stderr)

PRECO_PLANOS = {
    "1": ("Basic", 90.00),
    "2": ("Plus", 140.00),
    "3": ("Premium", 200.00),
    "4": ("Fidelidade", 220.00),
    "5": ("Diarista", 35.00)
}

TABELA_SALARIOS_CARGOS = {
    "1": ("Recepcionista", 1800.00),
    "2": ("Auxiliar de Limpeza", 1600.00),
    "3": ("Gerente de Unidade", 4500.00),
    "4": ("Professor", 2800.00),
    "5": ("Estagiario de Nivel Medio", 1200.00),
    "6": ("Estagiario de Nivel Superior", 1400.00)
}

TABELA_DDIS = {
    "1": ("Brasil", "55"),
    "2": ("Portugal", "351"),
    "3": ("Estados Unidos", "1"),
    "4": ("Angola", "244"),
    "5": ("Moçambique", "258"),
    "6": ("São Tomé e Príncipe", "239"),
    "7": ("Timor-Leste", "670"),
    "8": ("Estados Unidos", "1"),
    "9": ("outros", "DDI_MANUAL")
}

TABELA_DDDS_BR = {
    "1": ("Ceará", ["85", "88"]),
    "2": ("São Paulo", ["11", "12", "13", "14", "15", "16", "17", "18", "19"]),
    "3": ("Rio de Janeiro", ["21", "22", "24"]),
    "4": ("Minas Gerais", ["31", "32", "33", "34", "35", "37", "38"]),
    "5": ("Bahia", ["71", "73", "74", "75", "77"]),
    "6": ("outros", "DDD_MANUAL")
}

TAXA_FIXA_PERSONAL = 250.00   
CUSTO_DIARIA_PRESTADOR = 80.00 

alunos_cadastrados = []
funcionarios_cadastrados = []
prestadores_cadastrados = []
candidatos_cadastrados = [] # Banco de Talentos integrado ao escopo global

personais_cadastrados = [
    Personal(nome="Moniq Peixoto", idade=25, genero="Feminino", email="moniq@fittrack.com", contato="85999991111", 
             endereco="Rua da Academia, 100", cpf="00000000001", especialidade="Musculacao", valor=0.0, 
             cref="CREF-000001", banco="Banco do Brasil", agencia="0001", conta="1000-1", taxa_academia=0.0),
    Personal(nome="Sthefany Silva", idade=24, genero="Feminino", email="sthefany@fittrack.com", contato="85999992222", 
             endereco="Rua da Academia, 100", cpf="00000000002", especialidade="Pilates / Funcional", valor=0.0, 
             cref="CREF-000002", banco="Itau", agencia="0001", conta="2000-2", taxa_academia=0.0),
    Personal(nome="David Wytalo", idade=27, genero="Masculino", email="david@fittrack.com", contato="85999993333", 
             endereco="Rua da Academia, 100", cpf="00000000003", especialidade="Cardio / HIIT", valor=0.0, 
             cref="CREF-000003", banco="Bradesco", agencia="0001", conta="3000-3", taxa_academia=0.0),
    Personal(nome="Zaion Luz", idade=26, genero="Masculino", email="zaion@fittrack.com", contato="85999994444", 
             endereco="Rua da Academia, 100", cpf="00000000004", especialidade="Crosstraining", valor=0.0, 
             cref="CREF-000004", banco="Santander", agencia="0001", conta="4000-4", taxa_academia=0.0)
]

for p in personais_cadastrados:
    if not getattr(p, '_matricula_gerada', None):
        ano_atual = datetime.now().year
        num_aleatorio = random.randint(10000, 99999)
        p._matricula_gerada = f"FT-{ano_atual}-{num_aleatorio}"

def salvar_dados_json():
    dados = {
        "alunos": [], "funcionarios": [], "personais": [], "prestadores": [], "candidatos": []
    }
    
    for a in alunos_cadastrados:
        dados["alunos"].append({
            "nome": a.nome, "idade": a.idade, "genero": getattr(a, 'genero', ''), "email": a.email,
            "contato": a.contato, "endereco": a.endereco, "cpf": obter_cpf_seguro(a), "tipo_aluno": getattr(a, 'tipo_aluno', 'MENSALISTA'),
            "personal_vinculado": getattr(a, 'personal_vinculado', None), "autorizacao_responsavel": getattr(a, 'autorizacao_responsavel', False),
            "nome_responsavel": getattr(a, 'nome_responsavel', None), "contato_responsavel": getattr(a, 'contato_responsavel', None),
            "nome_social": getattr(a, 'nome_social', None), "necessidades_especiais": getattr(a, 'necessidades_especiais', None),
            "forma_pagamento": getattr(a, 'forma_pagamento', ''), "auto_declaracao_saude": getattr(a, 'auto_declaracao_saude', True),
            "objetivo": getattr(a, 'objetivo', ''), "plano": getattr(a, 'plano', ''), "numero_cartao": getattr(a, 'numero_cartao', None),
            "titular_cartao": getattr(a, 'titular_cartao', None), "validade_cartao": getattr(a, 'validade_cartao', None),
            "cvv": getattr(a, 'cvv', None), "dia_vencimento": getattr(a, 'dia_vencimento', 10), "foto": getattr(a, 'foto', ''),
            "status": getattr(a, 'status', 'Ativo'), "infracoes": getattr(a, 'infracoes', 0),
            "_matricula_gerada": getattr(a, '_matricula_gerada', ''), "_historico_infrações": getattr(a, '_historico_infrações', []),
            "consentimento_lgpd": getattr(a, 'consentimento_lgpd', True)
        })
        
    for f in funcionarios_cadastrados:
         dados["funcionarios"].append({
            "nome": f.nome, "idade": f.idade, "genero": getattr(f, 'genero', ''), "email": f.email, "contato": f.contato,
            "endereco": f.endereco, "cpf": obter_cpf_seguro(f), "cargo": f.cargo, "salario_base": f.salario_base,
            "ctps": getattr(f, 'ctps', ''), "tipo_contrato": f.tipo_contrato, "data_admissao": getattr(f, 'data_admissao', ''),
            "horario_entrada": getattr(f, 'horario_entrada', ''), "horario_saida": getattr(f, 'horario_saida', ''),
            "banco": getattr(f, 'banco', ''), "agencia": getattr(f, 'agencia', ''), "conta": getattr(f, 'conta', ''),
            "nome_responsavel": getattr(f, 'nome_responsavel', None), "contato_responsavel": getattr(f, 'contato_responsavel', None),
            "curso_estagio": getattr(f, 'curso_estagio', None), "escola_estagio": getattr(f, 'escola_estagio', None),
            "foto": getattr(f, 'foto', ''), "_infracoes_func": getattr(f, '_infracoes_func', 0),
            "_historico_infrações": getattr(f, '_historico_infrações', []), "_matricula_gerada": getattr(f, '_matricula_gerada', ''),
            "consentimento_lgpd": getattr(f, 'consentimento_lgpd', True)
        })

    for p in personais_cadastrados:
        p_cpf = obter_cpf_seguro(p)
        if p_cpf not in ["00000000001", "00000000002", "00000000003", "00000000004"]:
            dados["personais"].append({
                "nome": p.nome, "idade": p.idade, "genero": getattr(p, 'genero', ''), "email": p.email, "contato": p.contato,
                "endereco": p.endereco, "cpf": p_cpf, "especialidade": p.especialidade, "valor": p.valor,
                "cref": p.cref, "banco": getattr(p, 'banco', ''), "agencia": getattr(p, 'agencia', ''), "conta": getattr(p, 'conta', ''),
                "taxa_academia": p.taxa_academia, "nome_social": getattr(p, 'nome_social', None), "foto": getattr(p, 'foto', ''),
                "cnpj": getattr(p, 'cnpj', ''), "_matricula_gerada": getattr(p, '_matricula_gerada', '')
            })

    for t in prestadores_cadastrados:
        dados["prestadores"].append({
            "nome": t.nome, "idade": t.idade, "genero": getattr(t, 'genero', ''), "email": t.email, "contato": t.contato,
            "endereco": t.endereco, "cpf": obter_cpf_seguro(t), "regime": t.regime, "servico": t.servico,
            "valor_custo": t.valor_custo, "data_inicio": t.data_inicio, "data_fim": t.data_fim,
            "banco": getattr(t, 'banco', ''), "agencia": getattr(t, 'agencia', ''), "conta": getattr(t, 'conta', ''),
            "empresa": t.empresa, "foto": getattr(t, 'foto', ''), "_matricula_gerada": getattr(t, '_matricula_gerada', '')
        })

    for cand in candidatos_cadastrados:
        dados["candidatos"].append(cand)

    with open("fittrack_database.json", "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

def carregar_dados_json():
    global alunos_cadastrados, funcionarios_cadastrados, personais_cadastrados, prestadores_cadastrados, candidatos_cadastrados
    if not os.path.exists("fittrack_database.json"):
        return

    try:
        with open("fittrack_database.json", "r", encoding="utf-8") as f:
            dados = json.load(f)
            
        alunos_cadastrados.clear()
        funcionarios_cadastrados.clear()
        prestadores_cadastrados.clear()
        candidatos_cadastrados.clear()
        
        personais_cadastrados = [p for p in personais_cadastrados if obter_cpf_seguro(p) in ["00000000001", "00000000002", "00000000003", "00000000004"]]

        for a in dados.get("alunos", []):
            try:
                aluno = criar_objeto_seguro(Aluno, a["nome"], a["idade"], a["genero"], a["email"], a["contato"], a["endereco"], a["cpf"], a["tipo_aluno"], a["personal_vinculado"], a["autorizacao_responsavel"], a["nome_responsavel"], a["contato_responsavel"], a["nome_social"], a["necessidades_especiais"], a["forma_pagamento"], a["auto_declaracao_saude"], objective=a["objetivo"], plano=a["plano"], numero_cartao=a["numero_cartao"], titular_cartao=a["titular_cartao"], validade_cartao=a["validade_cartao"], cvv=a["cvv"], dia_vencimento=a["dia_vencimento"], foto=a["foto"])
                aluno.status = a["status"]
                aluno.infracoes = a["infracoes"]
                aluno._matricula_gerada = a["_matricula_gerada"]
                aluno._historico_infrações = a["_historico_infrações"]
                aluno.consentimento_lgpd = a.get("consentimento_lgpd", True)
                alunos_cadastrados.append(aluno)
            except Exception: pass

        for f_data in dados.get("funcionarios", []):
            try:
                f = criar_objeto_seguro(Funcionario, f_data["nome"], f_data["idade"], f_data["genero"], f_data["email"], f_data["contato"], f_data["endereco"], f_data["cpf"], f_data["cargo"], f_data["salario_base"], f_data["ctps"], f_data["tipo_contrato"], f_data["data_admissao"], f_data["horario_entrada"], f_data["horario_saida"], f_data["banco"], f_data["agencia"], f_data["conta"], f_data["nome_responsavel"], f_data["contato_responsavel"], foto=f_data["foto"])
                f._infracoes_func = f_data["_infracoes_func"]
                f._historico_infrações = f_data["_historico_infrações"]
                f._matricula_gerada = f_data["_matricula_gerada"]
                f.curso_estagio = f_data.get("curso_estagio")
                f.escola_estagio = f_data.get("escola_estagio")
                f.consentimento_lgpd = f_data.get("consentimento_lgpd", True)
                funcionarios_cadastrados.append(f)
            except Exception: pass

        for p_data in dados.get("personais", []):
            try:
                if p_data["cpf"] in ["00000000001", "00000000002", "00000000003", "00000000004"]:
                    continue
                p = criar_objeto_seguro(Personal, p_data["nome"], p_data["idade"], p_data["genero"], p_data["email"], p_data["contato"], p_data["endereco"], p_data["cpf"], p_data["especialidade"], p_data["valor"], p_data["cref"], p_data["banco"], p_data["agencia"], p_data["conta"], p_data["taxa_academia"], p_data["nome_social"], foto=p_data["foto"])
                p.cnpj = p_data.get("cnpj", "")
                p._matricula_gerada = p_data.get("_matricula_gerada", "")
                personais_cadastrados.append(p)
            except Exception: pass

        for t_data in dados.get("prestadores", []):
            try:
                t = criar_objeto_seguro(Terceirizado, t_data["nome"], t_data["idade"], t_data["genero"], t_data["email"], t_data["contato"], t_data["endereco"], t_data["cpf"], t_data["regime"], t_data["servico"], t_data["valor_custo"], t_data["data_inicio"], t_data["data_fim"], t_data["banco"], t_data["agencia"], t_data["conta"], t_data["empresa"], foto=t_data["foto"])
                t._matricula_gerada = t_data["_matricula_gerada"]
                prestadores_cadastrados.append(t)
            except Exception: pass

        for cand_data in dados.get("candidatos", []):
            candidatos_cadastrados.append(cand_data)

    except Exception:
        pass

def obter_cpf_seguro(membro):
    return str(getattr(membro, 'cpf', None) or getattr(membro, 'CPF', '00000000000'))

def gerar_matricula(membro):
    if hasattr(membro, '_matricula_gerada') and membro._matricula_gerada:
        return membro._matricula_gerada
    ano_atual = datetime.now().year
    num_aleatorio = random.randint(10000, 99999)
    nova_matricula = f"FT-{ano_atual}-{num_aleatorio}"
    membro._matricula_gerada = nova_matricula
    return nova_matricula

def buscar_todas_pessoas_por_cpf_ou_matricula(termo):
    resultados = []
    for lista in [alunos_cadastrados, funcionarios_cadastrados, personais_cadastrados, prestadores_cadastrados]:
        for p in lista:
            if obter_cpf_seguro(p) == termo or gerar_matricula(p) == termo:
                resultados.append(p)
    return resultados

def ler_inteiro(mensagem):
    while True:
        try: return int(input(mensagem))
        except ValueError: print("Erro: Digite um numero inteiro valido.")

def capturar_contato_automatico():
    print("\n[ CONFIGURAÇÃO DO TELEFONE / CONTATO ]")
    for k, v in TABELA_DDIS.items():
        print(f"{k}. {v[0] if k != '9' else 'Outros'}")
    
    sel_pais = input("Opção: ").strip()
    ddi = "55"
    if sel_pais == "9":
        ddi = input("Digite o DDI do país desejado: ").strip().replace("+", "")
    else:
        ddi = TABELA_DDIS.get(sel_pais, ("Brasil", "55"))[1]
    
    ddd = ""
    if ddi == "55":
        print("\nSelecione a Região (Estado):")
        for k, v in TABELA_DDDS_BR.items():
            if k == "6":
                print(f"{k}. Outros")
            else:
                print(f"{k}. {v[0]} (DDDs: {', '.join(v[1])})")
        sel_ddd = input("Opção ou digite o DDD direto: ").strip()
        if sel_ddd == "6":
            ddd = input("Digite o DDD desejado: ").strip()
        elif sel_ddd in TABELA_DDDS_BR:
            lista_ddds = TABELA_DDDS_BR[sel_ddd][1]
            if len(lista_ddds) > 1:
                print(f"\nA região possui múltiplos DDDs. Selecione um:")
                for idx, item_ddd in enumerate(lista_ddds, 1):
                    print(f"{idx}. {item_ddd}")
                while True:
                    op_ddd = input("Opção: ").strip()
                    try:
                        idx_ddd = int(op_ddd) - 1
                        if 0 <= idx_ddd < len(lista_ddds):
                            ddd = lista_ddds[idx_ddd]
                            break
                    except ValueError:
                        pass
                    print("Opção inválida.")
            else:
                ddd = lista_ddds[0]
        else:
            ddd = sel_ddd
    else:
        ddd = input("Digite o código de área/região local: ").strip()
        
    numero = input("Digite o número do telefone (Apenas números): ").strip().replace("-", "").replace(" ", "")
    contato_final = f"{ddi}{ddd}{numero}"
    
    if not ContatoValidator.validar_telefone(f"({ddd}) {numero}" if ddi == "55" else contato_final):
        print("[AVISO] Formato de telefone suspeito ou inválido, mas aceito em modo fallback CLI.")
        
    print(f"Contato Formatado pelo Sistema: +{contato_final}")
    return contato_final

def validar_cpf():
    while True:
        cpf = input("CPF (Somente 11 numeros): ").strip()
        if DocumentoValidator.validar_cpf(cpf): 
            return DocumentoValidator.limpar_mascara(cpf)
        print("❌ CPF INVÁLIDO pelo algoritmo de verificação nacional! Tente novamente.")

def validar_email():
    while True:
        email = input("Email: ").strip()
        if ContatoValidator.validar_email(email): 
            return email
        print("❌ Estrutura de E-mail Inválida! Tente novamente.")

def capturar_endereco():
    print("\n[ Informacoes de Endereco ]")
    tipo = "Rua"
    opcao_tipo = input("Tipo: 1. Rua | 2. Avenida | 3. Outro: ").strip()
    if opcao_tipo == "2": tipo = "Avenida"
    elif opcao_tipo == "3": tipo = input("Digite o tipo: ").strip().capitalize()

    nome_logradouro = input(f"Nome do(a) {tipo}: ").strip()
    numero = input("Numero (Em branco para S/N): ").strip() or "S/N"
    bairro = input("Bairro: ").strip()
    
    while True:
        cep = input("CEP (Somente 8 numeros): ").strip()
        if len(cep) == 8 and cep.isdigit(): break
        print("CEP Invalido!")
        
    return f"{tipo} {nome_logradouro}, No {numero}, Bairro: {bairro}, CEP: {cep}"

def database_foto_handler():
    foto = input("Caminho do arquivo da foto (Deixe em branco para nenhum): ").strip()
    return foto if foto else ""

def validar_data(mensagem):
    while True:
        data_str = input(mensagem).strip()
        try:
            datetime.strptime(data_str, "%Y-%m-%d")
            return data_str
        except ValueError:
            print("Use o formato AAAA-MM-DD.")

def validar_horario(mensagem):
    while True:
        hora_str = input(mensagem).strip()
        try:
            datetime.strptime(hora_str, "%H:%M")
            return hora_str
        except ValueError:
            print("Use o formato HH:MM.")

def validar_cartao_credito():
    print("\n[ EXIGÊNCIA DE SEGURANÇA: CADASTRO DE CARTÃO DE CRÉDITO OBRIGATÓRIO ]")
    while True:
        num_cartao = input("Número do Cartão: ").strip()
        if CartaoValidator.validar_numero_luhn(num_cartao):
            break
        print("❌ Número de Cartão Inválido pelo Algoritmo de Luhn!")
        
    titular_cartao = input("Nome do Titular (como no cartão): ").strip().upper()
    
    while True:
        validade = input("Validade (MM/AA): ").strip()
        if len(validade) == 5 and validade[2] == "/":
            try:
                mes = int(validade[:2])
                ano = int(validade[3:])
                if CartaoValidator.validar_validade(mes, ano):
                    break
                else:
                    print("❌ Cartão expirado no calendário atual do sistema!")
                    continue
            except ValueError:
                pass
        print("Validade Inválida! Use o formato MM/AA (Ex: 12/29).")
        
    while True:
        cvv = input("CVV (3 ou 4 dígitos): ").strip()
        if cvv.isdigit() and (len(cvv) == 3 or len(cvv) == 4):
            break
        print("CVV Inválido!")
        
    return num_cartao, titular_cartao, validade, cvv

def capturar_dados_bancarios_validados():
    while True:
        banco = input("Banco: ").strip()
        agencia = input("Agencia (Apenas números): ").strip()
        conta = input("Conta Corrente: ").strip()
        if banco and agencia.isdigit() and conta:
            return banco, agencia, conta
        print("Erro de validação! Todos os campos bancários são obrigatórios e a Agência deve ser inteiramente numérica.")

def validar_aso_obrigatorio(tipo_aso="ADMISSIAL"):
    print(f"\n[ EXIGÊNCIA LEGAL: AVALIAÇÃO DE SAÚDE OCUPACIONAL ({tipo_aso}) ]")
    while True:
        aso = input(f"O profissional realizou o ASO {tipo_aso} e está APTO? (Sim/Não): ").strip().upper()
        if aso.startswith("S"):
            data_aso = datetime.now().strftime("%Y-%m-%d")
            print(f"ASO {tipo_aso} validado e homologado em: {data_aso}")
            return True
        print(f"ALERTA BLOCK LEGAL: Procedimento travado. Exige-se ASO {tipo_aso} apto!")

def termo_consentimento_lgpd():
    print("\n[ TERMO DE CONSENTIMENTO - LEI GERAL DE PROTEÇÃO DE DADOS (LGPD) ]")
    print("Para fins cadastrais, de segurança biométrica e conformidade trabalhista/financeira,")
    print("solicitamos autorização para o tratamento e armazenamento seguro dos seus dados.")
    aceite = input("O membro concorda com os termos de privacidade da academia? (Sim/Não): ").strip().upper()
    return aceite.startswith("S")

def criar_objeto_seguro(classe, *args, **kwargs):
    sig = inspect.signature(classe.__init__)
    parametros = list(sig.parameters.keys())
    if 'self' in parametros:
        parametros.remove('self')
    pos_args = list(args)
    kw_args = kwargs.copy()
    argumentos_finais = {}
    for i, p in enumerate(parametros):
        if i < len(pos_args):
            argumentos_finais[p] = pos_args[i]
        elif p in kw_args:
            argumentos_finais[p] = kw_args[p]
    if 'foto' in parametros and 'foto' not in argumentos_finais:
        argumentos_finais['foto'] = kw_args.get('foto', '')
    try:
        return classe(**argumentos_finais)
    except TypeError:
        return classe(*pos_args)

def menu_cadastro_aluno(cpf_vinculado=None, dados_membro_vinculado=None):
    print("\n--- CADASTRO DE ALUNO ---")
    cpf = cpf_vinculado if cpf_vinculado else validar_cpf()
    
    if dados_membro_vinculado:
        pessoa_existente = dados_membro_vinculado
    else:
        encontrados = buscar_todas_pessoas_por_cpf_ou_matricula(cpf)
        ja_aluno = [m for m in encontrados if m.__class__.__name__ == "Aluno"]
        if ja_aluno:
            print("Aviso: Este membro já está cadastrado como Aluno!")
            return ja_aluno[0]
        pessoa_existente = encontrados[0] if encontrados else None

    if not termo_consentimento_lgpd():
        print("Cadastro cancelado por falta de consentimento LGPD.")
        return None

    if pessoa_existente:
        print(f"Aviso: Resgatando dados base de: {pessoa_existente.nome}")
        nome, idade = pessoa_existente.nome, pessoa_existente.idade
        genero = getattr(pessoa_existente, 'genero', 'Nao Informado')
        email, contato, endereco = pessoa_existente.email, pessoa_existente.contato, pessoa_existente.endereco
        nome_social = getattr(pessoa_existente, 'nome_social', None)
        foto = getattr(pessoa_existente, 'foto', "")
    else:
        nome = input("Nome Completo: ").strip()
        nome_social = input("Nome Social (Em branco se nao houver): ").strip() or None
        idade = ler_inteiro("Idade: ")
        genero = input("Genero: ").strip()
        email = validar_email()
        contato = capturar_contato_automatico()
        endereco = capturar_endereco()
        foto = database_foto_handler()

    necessidades_especiais = input("Restricao medica? (Em branco se nao houver): ").strip() or None

    if cpf_vinculado:
        print("\n[ BENEFÍCIO DETECTADO: Colaborador treina Grátis (Plano Corporativo Livre) ]")
        plano, valor_plano = "Premium (Corporativo)", 0.00
        tipo_aluno = "MENSALISTA"
        forma_pagamento = "Isento - Benefício de Funcionário"
        num_cartao, titular_cartao, val_cartao, cvv_cartao = None, None, None, None
    else:
        print("\n--- SELECAO DE PLANOS ---")
        for k, v in PRECO_PLANOS.items():
            print(f"{k}. {v[0]} - R$ {v[1]:.2f}")

        while True:
            op = input("Escolha o plano (1-5): ").strip()
            if op in PRECO_PLANOS:
                plano, valor_plano = PRECO_PLANOS[op]
                tipo_aluno = "DIARISTA" if op == "5" else "MENSALISTA"
                break
            print("Opcao invalida!")

        print("\nFormas de Pagamento Aceitas: Pix, Boleto, Cartao")
        forma_pagamento = input("Forma de Pagamento: ").strip()
        num_cartao, titular_cartao, val_cartao, cvv_cartao = validar_cartao_credito()

    auto_saude = input("Declaracao de saude (APTO/INAPTO): ").strip().upper() == "APTO"
    objetivo = input("Objetivo do Treino: ").strip()
    
    nome_resp, contato_resp, autorizacao = None, None, False
    if idade < 18:
        print("\n[ ALUNO MENOR DE IDADE DETECTADO ]")
        nome_resp = input("Nome do Responsavel: ").strip()
        contato_resp = capturar_contato_automatico()
        autorizacao = True

    personal_vinculado = None
    while True:
        vincular = input("Deseja treinar com personal? (Sim/Não): ").strip().upper()
        if vincular.startswith("S"):
            print("\nComo deseja selecionar o Personal?")
            print("1. Escolher um dos profissionais da Academia")
            print("2. Trazer/Cadastrar meu próprio Personal particular")
            print("3. Voltar / Continuar sem Personal")
            opcao_p = input("Opção: ").strip()

            if opcao_p == "1":
                if personais_cadastrados:
                    print("\nPersonais Disponíveis:")
                    for i, p in enumerate(personais_cadastrados, 1):
                        print(f"{i}. {p.nome} (Especialidade: {p.especialidade})")
                    print(f"{len(personais_cadastrados) + 1}. Voltar ao menu anterior")
                    
                    escolha = input("Selecione o número do Personal: ").strip()
                    try:
                        idx = int(escolha) - 1
                        if idx == len(personais_cadastrados):
                            continue
                        if 0 <= idx < len(personais_cadastrados):
                            personal_vinculado = personais_cadastrados[idx].nome
                            break
                    except ValueError:
                        print("Opção inválida.")
                else:
                    print("Nenhum Personal trainer disponível no momento.")
                    break
            elif opcao_p == "2":
                print("\n[ CADASTRO DO PERSONAL PARTICULAR EXTERNO ]")
                novo_p = menu_cadastro_personal()
                if novo_p:
                    personal_vinculado = novo_p.nome
                break
            elif opcao_p == "3":
                break
        else:
            break
       
    try:
        aluno = criar_objeto_seguro(
            Aluno, nome, idade, genero, email, contato, endereco, cpf, tipo_aluno,
            nome_responsavel=nome_resp, contato_responsavel=contato_resp, autorizacao_responsavel=autorizacao,
            plano=plano, forma_pagamento=forma_pagamento, numero_cartao=num_cartao, titular_cartao=titular_cartao,
            validade_cartao=val_cartao, cvv=cvv_cartao, auto_declaracao_saude=auto_saude, objective=objetivo,
            necessidades_especiais=necessidades_especiais, nome_social=nome_social
        )
        
        if hasattr(aluno, 'foto') and not aluno.foto:
            aluno.foto = foto
        aluno.personal_vinculado = personal_vinculado
        aluno._historico_infrações = []
        aluno.consentimento_lgpd = True
        gerar_matricula(aluno)
        
        alunos_cadastrados.append(aluno)
        print("\nAluno matriculado com sucesso!")
        salvar_dados_json()
        return aluno
    except Exception as e:
        print(f"\n❌ Erro crítico ao instanciar o Aluno: {e}")
        return None

def menu_cadastro_funcionario():
    print("\n--- CADASTRO DE FUNCIONARIO ---")
    cpf = validar_cpf()
    
    for f in funcionarios_cadastrados:
        if obter_cpf_seguro(f) == cpf:
            print("Erro: Ja cadastrado como Funcionario.")
            return None

    if not termo_consentimento_lgpd():
        print("Procedimento travado: Consentimento de uso de dados negado.")
        return None

    encontradosBase = buscar_todas_pessoas_por_cpf_ou_matricula(cpf)
    pessoa_existente = encontradosBase[0] if encontradosBase else None
    
    if pessoa_existente:
        print(f"Aviso: Resgatando dados base de: {pessoa_existente.nome}")
        nome, idade = pessoa_existente.nome, pessoa_existente.idade
        genero = getattr(pessoa_existente, 'genero', 'Nao Informado')
        email, contato, endereco = pessoa_existente.email, pessoa_existente.contato, pessoa_existente.endereco
        foto = getattr(pessoa_existente, 'foto', "")
    else:
        nome = input("Nome Completo: ").strip()
        idade = ler_inteiro("Idade: ")
        if idade < 14: print("Proibido menor de 14 anos!"); return None
        genero = input("Genero: ").strip()
        email = validar_email()
        contato = capturar_contato_automatico()
        endereco = capturar_endereco()
        foto = database_foto_handler()

    curso_estagio, escola_estagio = None, None
    
    while True:
        print("\n--- CARGOS E SALÁRIOS PREDEFINIDOS ---")
        for k, v in TABELA_SALARIOS_CARGOS.items():
            print(f"{k}. {v[0]} - Salário Base: R$ {v[1]:.2f}")
        
        sel_cargo = input("Selecione o cargo (1-6): ").strip()
        if sel_cargo in TABELA_SALARIOS_CARGOS:
            cargo, salario_base = TABELA_SALARIOS_CARGOS[sel_cargo]
            
            if idade < 18:
                if cargo in ["Recepcionista", "Auxiliar de Limpeza", "Gerente de Unidade", "Professor", "Estagiario de Nivel Superior"]:
                    print(f"\n❌ ERRO DE LEGISLAÇÃO: Um funcionário menor de idade ({idade} anos) NÃO pode assumir regime CLT ou Estágio Superior.")
                    print("Por favor, selecione e corrija para a opção válida (Estagiario de Nivel Medio).")
                    continue
            
            if idade >= 18 and cargo == "Estagiario de Nivel Medio":
                print("\n❌ ERRO: Estágio de Nível Médio é exclusivo para menores de 18 anos.")
                continue
                
            break
        print("Opção inválida!")

    if cargo == "Professor":
        print("\n--- SELEÇÃO DE MODALIDADE DO PROFESSOR ---")
        print("1. Musculação\n2. Pilates\n3. Luta\n4. Dança")
        while True:
            sub_op = input("Escolha a modalidade (1-4): ").strip()
            if sub_op == "1": cargo = "Professor de Musculacao"; break
            elif sub_op == "2": cargo = "Professor de Pilates"; break
            elif sub_op == "3": cargo = "Professor de Luta"; break
            elif sub_op == "4": cargo = "Professor de Dança"; break
            print("Opção inválida!")

    if "Estagiario" in cargo:
        tipo_contrato = "ESTAGIARIO"
        if idade < 18:
            escola_estagio = input("Nome da Escola de Ensino Médio: ").strip()
        else:
            curso_estagio = input("Nome do Curso Superior (Faculdade): ").strip()
    else:
        tipo_contrato = "CLT"

    validar_aso_obrigatorio("ADMISSIAL")

    ctps = input("CTPS: ").strip()
    data_adm = datetime.now().strftime("%Y-%m-%d")
    
    # [ CORREÇÃO DE ERRO BLOQUEANTE DE JORNADA ]
    while True:
        h_entrada = validar_horario("Entrada (HH:MM): ")
        h_saida = validar_horario("Saida (HH:MM): ")
       
        valido, mensagem_erro = RH.validar_compatibilidade_jornada(tipo_contrato, h_entrada, h_saida)
        if not valido:
            print(f"\n❌ ERRO DE LEGISLAÇÃO (RH): {mensagem_erro}")
            print("Por favor, reajuste os horários para continuar o cadastro.")
            print("-" * 50)
            continue
        break
    
    banco, agencia, conta = capturar_dados_bancarios_validados()
    nome_resp, contato_resp = (input("Responsavel Legal (Menor de Idade): ").strip(), capturar_contato_automatico()) if idade < 18 else (None, None)

    try:
        novo_func = criar_objeto_seguro(Funcionario, nome, idade, genero, email, contato, endereco, cpf, cargo, salario_base, ctps, tipo_contrato, data_adm, h_entrada, h_saida, banco, agencia, conta, nome_resp, contato_resp, foto=foto)
        novo_func.escola_estagio = escola_estagio
        novo_func.curso_estagio = curso_estagio
        novo_func._infracoes_func = 0
        novo_func._historico_infrações = []
        novo_func.consentimento_lgpd = True
        gerar_matricula(novo_func)
        
        funcionarios_cadastrados.append(novo_func)
        print("\nFuncionario cadastrado com sucesso!")
        
        ja_e_aluno = False
        for al in alunos_cadastrados:
            if obter_cpf_seguro(al) == cpf:
                ja_e_aluno = True
                al.plano = "Premium (Corporativo - Isento)"
                al.forma_pagamento = "Isento - Benefício de Funcionário"
                print("Ficha de Aluno já existente atualizada com benefício de Isenção Corporativa!")
                break
        
        if not ja_e_aluno:
            print("\n[ ACIONANDO BENEFÍCIO ]: Criando matrícula de aluno gratuita automaticamente...")
            menu_cadastro_aluno(cpf_vinculado=cpf, dados_membro_vinculado=novo_func)

        salvar_dados_json()
        
        print("\n[ ENTRADA IMEDIATA NO PERFIL DO NOVO COLABORADOR ]")
        painel_acoes_criticas_funcionario(novo_func)
        return novo_func
    except Exception as e:
        print(f"Erro ao cadastrar: {e}")
        return None

def menu_cadastro_personal():
    print("\n--- CADASTRO DE PERSONAL TRAINER (PJ) ---")
    cpf = validar_cpf()
    encontrados = buscar_todas_pessoas_por_cpf_ou_matricula(cpf)
    pessoa_existente = encontrados[0] if encontrados else None

    if pessoa_existente:
        nome, idade = pessoa_existente.nome, pessoa_existente.idade
        genero = getattr(pessoa_existente, 'genero', 'Nao Informado')
        email, contato, endereco = pessoa_existente.email, pessoa_existente.contato, pessoa_existente.endereco
        foto = getattr(pessoa_existente, 'foto', "")
    else:
        nome = input("Nome Completo: ").strip()
        id_lida = ler_inteiro("Idade: ")
        idade = id_lida
        if idade < 18: print("Erro: Menores de idade nao podem possuir CREF."); return None
        genero = input("Genero: ").strip()
        email = validar_email()
        contato = capturar_contato_automatico()
        endereco = capturar_endereco()
        foto = database_foto_handler()

    while True:
        cnpj = input("CNPJ da Empresa do Personal (PJ): ").strip()
        if DocumentoValidator.validar_cnpj(cnpj):
            cnpj = DocumentoValidator.limpar_mascara(cnpj) if hasattr(DocumentoValidator, 'limpar_mascara') else DocumentoValidator.limpar_maskara(cnpj)
            break
        print("❌ CNPJ inválido pelo algoritmo de verificação comercial! Tente novamente.")

    especialidade = input("Especialidade: ").strip()
    valor_hora = ler_inteiro("Valor Cobrado por Hora/Aula: R$ ")
    cref = input("Registro CREF: ").strip()
    validar_aso_obrigatorio("ADMISSIAL")

    taxa_academia = TAXA_FIXA_PERSONAL 
    print(f"\n[ DADOS BANCÁRIOS PARA REPASSE DE TAXAS ]")
    banco, agencia, conta = capturar_dados_bancarios_validados()

    try:
        novo_personal = criar_objeto_seguro(Personal, nome=nome, idade=idade, genero=genero, email=email, contato=contato, endereco=endereco, cpf=cpf, especialidade=especialidade, valor=valor_hora, cref=cref, banco=banco, agencia=agencia, conta=conta, taxa_academia=taxa_academia, foto=foto)
        if hasattr(novo_personal, 'foto') and not novo_personal.foto:
            novo_personal.foto = foto
        novo_personal.cnpj = cnpj
        gerar_matricula(novo_personal)
        
        personais_cadastrados.append(novo_personal)
        print("\nPersonal Trainer cadastrado com sucesso!")
        salvar_dados_json()
        return novo_personal
    except Exception as e:
        print(f"Erro ao cadastrar: {e}")
        return None

def menu_cadastro_terceirizado():
    print("\n--- CADASTRO DE PRESTADOR DE SERVICO (TEMPORÁRIO) ---")
    cpf = validar_cpf()
    encontrados = buscar_todas_pessoas_por_cpf_ou_matricula(cpf)
    pessoa_existente = encontrados[0] if encontrados else None

    if pessoa_existente:
        nome, idade = pessoa_existente.nome, pessoa_existente.idade
        genero = getattr(pessoa_existente, 'genero', 'Nao Informado')
        email, contato, endereco = pessoa_existente.email, pessoa_existente.contato, pessoa_existente.endereco
        foto = getattr(pessoa_existente, 'foto', "")
    else:
        nome = input("Nome Completo: ").strip()
        idade = ler_inteiro("Idade: ")
        genero = input("Genero: ").strip()
        email = validar_email()
        contato = capturar_contato_automatico()
        endereco = capturar_endereco()
        foto = database_foto_handler()
        
    regime = input("Regime (TERCEIRIZADO ou DIARISTA): ").strip().upper()
    validar_aso_obrigatorio("ADMISSIAL")

    if regime == "TERCEIRIZADO":
        empresa = input("Nome da Empresa Parceira: ").strip()
        valor_custo = ler_inteiro("Valor Mensal do Contrato: R$ ")
    else:
        empresa = None
        valor_custo = CUSTO_DIARIA_PRESTADOR
        
    servico = input("Servico Prestado: ").strip()
    data_inicio = validar_data("Data de Inicio (AAAA-MM-DD): ")
    data_fim = validar_data("Data de Fim (AAAA-MM-DD): ")
    
    print("\n[ DADOS BANCÁRIOS DO PRESTADOR ]")
    banco, agencia, conta = capturar_dados_bancarios_validados()

    try:
        novo_prestador = criar_objeto_seguro(Terceirizado, nome, idade, genero, email, contato, endereco, cpf, regime, servico, valor_custo, data_inicio, data_fim, banco, agencia, conta, empresa, foto=foto)
        if hasattr(novo_prestador, 'foto') and not novo_prestador.foto:
            novo_prestador.foto = foto
        gerar_matricula(novo_prestador)
        
        prestadores_cadastrados.append(novo_prestador)
        print(f"\nPrestador registrado com sucesso!")
        salvar_dados_json()
        return novo_prestador
    except Exception as e:
        print(f"Erro ao registrar: {e}")
        return None

def formatar_tabela_membros(lista_membros, titulo):
    print(f"\n--- RELATORIO: {titulo.upper()} ---")
    if not lista_membros:
        print("Nenhum registro localizado para esta categoria.")
        return
    print(f"{'MATRICULA':<15} | {'NOME COMPLETO':<25} | {'CATEGORIA':<13} | {'CARGO / PLANO':<15} | {'STATUS / CONTRATO':<18}")
    print("-" * 96)
    for m in sorted(lista_membros, key=lambda x: x.nome.lower()):
        matricula = gerar_matricula(m)
        type_name = m.__class__.__name__
        detalhe = getattr(m, 'plano', getattr(m, 'cargo', getattr(m, 'especialidade', getattr(m, 'servico', 'N/A'))))
        status = getattr(m, 'status', getattr(m, 'tipo_contrato', 'Ativo'))
        print(f"{matricula:<15} | {m.nome[:25]:<25} | {type_name:<13} | {detalhe[:15]:<15} | {status:<18}")
    print("-" * 96)

def emitir_contracheque(func):
    salario = func.salario_base
    
    # CORREÇÃO TRABALHISTA: Estagiário não sofre desconto de INSS ou IRPF por ley
    if getattr(func, 'tipo_contrato', '').upper() == "ESTAGIARIO":
        inss = 0.0
        irpf = 0.0
    else:
        inss = salario * 0.09 if salario <= 2800 else salario * 0.11
        irpf = salario * 0.075 if salario > 2500 else 0.0
        
    liquido = salario - inss - irpf
    
    print("\n" + "="*50)
    print("            DEMONSTRATIVO DE PAGAMENTO / CONTRACHEQUE       ")
    print("="*50)
    print(f"Empresa: FITTRACK GESTAO DE ACADEMIA LTDA")
    print(f"Funcionario: {func.nome:<30} Matrícula: {gerar_matricula(func)}")
    print(f"Cargo: {func.cargo:<30} Regime: {func.tipo_contrato}")
    print("-" * 50)
    print(f" Descrição                  Vencimentos      Descontos")
    print(f" 001 Salário Base           R$ {salario:<12.2f}")
    if getattr(func, 'tipo_contrato', '').upper() != "ESTAGIARIO":
        print(f" 405 INSS Retido                             R$ {inss:.2f}")
        if irpf > 0:
            print(f" 410 IRPF Retido                             R$ {irpf:.2f}")
    else:
        print(" [ISENTO DE DESCONTOS PREVIDENCIÁRIOS - REGIME ESTÁGIO]")
    print("-" * 50)
    print(f" Total de Vencimentos: R$ {salario:.2f}")
    print(f" Total de Descontos:   R$ {inss + irpf:.2f}")
    print(f" VALOR LÍQUIDO:        R$ {liquido:.2f}")
    print("-" * 50)
    print(f"Depósito Bancário: Banco {getattr(func,'banco','N/A')} Ag: {getattr(func,'agencia','N/A')} C/C: {getattr(func,'conta','N/A')}")
    print("="*50)

def aplicar_sistema_infracao(membro):
    print("\n--- REGISTRO HISTÓRICO DE INFRAÇÕES DISCIPLINARES ---")
    relato = input("Relato detalhado do acontecimento: ").strip()
    data_registro = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    inf_dict = {"data": data_registro, "tipo": "Advertência", "relato": relato}
    if not hasattr(membro, '_historico_infrações'): membro._historico_infrações = []
    membro._historico_infrações.append(inf_dict)
    
    if membro.__class__.__name__ == "Aluno":
        if hasattr(membro, 'aplicar_infracao'):
            membro.aplicar_infracao(relato)
        else:
            membro.infracoes = getattr(membro, 'infracoes', 0) + 1
    elif membro.__class__.__name__ == "Funcionario":
        membro._infracoes_func = getattr(membro, '_infracoes_func', 0) + 1
    print("Infração registrada com sucesso.")
    salvar_dados_json()

def painel_acoes_criticas_funcionario(membro_selecionado):
    while True:
        total_infracoes = getattr(membro_selecionado, '_infracoes_func', 0)
        
        # GATILHO COMPLIANCE TRABALHISTA: 4 Infrações gera Demissão/Desligamento imediato
        if total_infracoes >= 4:
            membro_selecionado.status = "Demitido / Desligado por Justa Causa"
            data_demissao = datetime.now().strftime("%Y-%m-%d")
            hora_demissao = datetime.now().strftime("%H:%M")
            
            print("\n" + "❌ "*25)
            print("  ALERTA DE SEGURANÇA JURÍDICA: CONTRATO RESCINDIDO POR JUSTA CAUSA  ")
            print(" " + "❌ "*24)
            print("\n==================================================")
            print("        TERMO DE RESCISÃO DE CONTRATO DE TRABALHO         ")
            print("==================================================")
            print(f"EMPRESA:       FITTRACK GESTAO DE ACADEMIA LTDA")
            print(f"COLABORADOR:   {membro_selecionado.nome.upper()}")
            print(f"MATRÍCULA:     {gerar_matricula(membro_selecionado)}")
            print(f"CPF:           {obter_cpf_seguro(membro_selecionado)}")
            print(f"REGIME:        {membro_selecionado.tipo_contrato} ({membro_selecionado.cargo})")
            print("-" * 50)
            print(f"DATA DO DESLIGAMENTO: {data_demissao} às {hora_demissao}")
            print(f"MOTIVO LEGAL: Art. 482 da CLT / Quebra Severa de Normas Internas")
            print(f"HISTÓRICO:    Atingiu o limite crítico de {total_infracoes} infrações disciplinares.")
            
            # Detalha as infrações cometidas no histórico
            print("\nFatos Registrados:")
            historico = getattr(membro_selecionado, '_historico_infrações', [])
            for idx, inf in enumerate(historico, 1):
                print(f"  {idx}. [{inf.get('data', 'N/A')}] - {inf.get('relato', 'Sem descrição')}")
            
            print("-" * 50)
            print("                 CÁLCULO DE RESCISÃO              ")
            print("-" * 50)
            if membro_selecionado.tipo_contrato == "ESTAGIARIO":
                print(" -> Bolsa Auxílio Proporcional / Dias Trabalhados")
                print(" -> Recesso Proporcional Concedido (Lei 11.788/08)")
                print(" -> Isento de Aviso Prévio e Multa de 40% do FGTS")
            else:
                print(" -> Saldo de Salário Proporcional")
                print(" -> Perda do direito ao Aviso Prévio e Seguro-Desemprego")
                print(" -> Retenção do Saldo do FGTS (Sem multa de 40%)")
            
            print("-" * 50)
            print("           GUIA DE ENCAMINHAMENTO OBRIGATÓRIO     ")
            print("-" * 50)
            print(f"EMISSÃO: EXAME MÉDICO DEMISSIONAL MANDATÓRIO")
            print(f"Prazo para Realização Clinica: Até 10 dias úteis contados a partir de hoje ({data_demissao}).")
            print("==================================================")
            print(" [BLOQUEIO TOTAL] Perfil desativado. Pressione Enter para voltar ao menu principal.")
            input()
            salvar_dados_json()
            break
            
        # Menu padrão se estiver com menos de 4 infrações
        print("\n" + "="*50)
        print(f"         FICHA CADASTRAL - FUNCIONARIO         ")
        print("="*50)
        print(f"Matricula:      {gerar_matricula(membro_selecionado)}")
        print(f"Nome Completo:  {membro_selecionado.nome}")
        print(f"CPF:            {obter_cpf_seguro(membro_selecionado)}")
        print(f"Endereco:       {membro_selecionado.endereco}")
        print(f"Cargo:          {membro_selecionado.cargo}")
        print(f"Contrato:       {membro_selecionado.tipo_contrato}")
        print(f"Salario Base:   R$ {membro_selecionado.salario_base:.2f}")
        print(f"Total Infrações: {total_infracoes}")
        print("="*50)
        
        print("\n[ AÇÕES DE GESTÃO CRÍTICA ]")
        print("1. Registrar Infração Disciplinar\n2. Emitir Contracheque Completo\n3. Voltar")
        opcao_acao = input("Escolha uma acao: ").strip()
        
        if opcao_acao == "1":
            aplicar_sistema_infracao(membro_selecionado)
        elif opcao_acao == "2":
            emitir_contracheque(membro_selecionado)
        elif opcao_acao == "3":
            break

def exibir_ficha_aluno_completa(membro):
    while True:
        print("\n" + "="*55)
        print("           INTEGRALIDADE DE CADASTRO: PERFIL DO ALUNO     ")
        print("="*55)
        
        print("[ DADOS PESSOAIS ]")
        print(f" Matrícula:        {gerar_matricula(membro)}")
        print(f" Nome Completo:     {membro.nome}")
        if getattr(membro, 'nome_social', None):
            print(f" Nome Social:       {membro.nome_social}")
        print(f" CPF:              {obter_cpf_seguro(membro)}")
        print(f" Idade:            {membro.idade} anos")
        print(f" Gênero:           {getattr(membro, 'genero', 'Não Informado')}")
        print(f" E-mail:           {membro.email}")
        print(f" Telefone/Contato: +{membro.contato}")
        print(f" Endereço:         {membro.endereco}")
        if getattr(membro, 'foto', None):
            print(f" Caminho da Foto:   {membro.foto}")
        print("-" * 55)
        
        print("[ PRONTUÁRIO E OBJETIVOS ]")
        print(f" Objetivo de Treino: {getattr(membro, 'objective', 'Não Informado')}")
        print(f" Restrição Médica:   {getattr(membro, 'necessidades_especiais', 'Nenhuma declarada')}")
        status_saude = "APTO (Autodeclaração)" if getattr(membro, 'auto_declaracao_saude', True) else "INAPTO (Exige Avaliação)"
        print(f" Status de Saúde:    {status_saude}")
        print("-" * 55)
        
        print("[ CONTRATO FINANCEIRO E PAGAMENTO ]")
        print(f" Tipo de Aluno:      {getattr(membro, 'tipo_aluno', 'MENSALISTA')}")
        print(f" Plano Contratado:   {getattr(membro, 'plano', 'N/A')}")
        print(f" Forma de Pagamento: {getattr(membro, 'forma_pagamento', 'N/A')}")
        print(f" Dia de Vencimento:  Dia {getattr(membro, 'dia_vencimento', 10)}")
        
        if getattr(membro, 'numero_cartao', None):
            num_oculto = f"**** **** **** {membro.numero_cartao[-4:]}" if len(membro.numero_cartao) >= 4 else membro.numero_cartao
            print(f" Cartão Cadastrado:  {num_oculto}")
            print(f" Titular do Cartão:  {getattr(membro, 'titular_cartao', 'N/A')}")
            print(f" Validade Cartão:    {getattr(membro, 'validade_cartao', 'N/A')}")
            print(f" Código CVV:         {getattr(membro, 'cvv', '***')}")
        else:
            print(" Cartão Cadastrado:  Nenhum cartão vinculado (Isento/Corporativo)")
        print("-" * 55)
        
        if membro.idade < 18 or getattr(membro, 'autorizacao_responsavel', False):
            print("[ RESPONSÁVEL LEGAL (ALUNO MENOR) ]")
            print(f" Autorização Pais:   { '✓ HOMOLOGADA' if getattr(membro, 'autorizacao_responsavel', False) else '❌ PENDENTE' }")
            print(f" Nome Responsável:   {getattr(membro, 'nome_responsavel', 'Não Informado')}")
            print(f" Contato Responsável: +{getattr(membro, 'contato_responsavel', 'Não Informado')}")
            print("-" * 55)
            
        print("[ GOVERNANÇA E LGPD ]")
        print(f" Personal Vinculado: {getattr(membro, 'personal_vinculado', 'Nenhum (Treino Livre)')}")
        print(f" Status no Sistema:  {getattr(membro, 'status', 'Ativo')}")
        print(f" Total Infração:     {getattr(membro, 'infracoes', 0)}")
        consentimento = "✓ ACEITO" if getattr(membro, 'consentimento_lgpd', True) else "❌ RECOBRADO"
        print(f" Consentimento LGPD: {consentimento}")
        print("="*55)
        
        print("\n[ AÇÕES DO PERFIL ]")
        print("1. Registrar Infração Disciplinar")
        print("2. Voltar ao Painel Anterior")
        op = input("Escolha uma acao: ").strip()
        
        if op == "1": 
            aplicar_sistema_infracao(membro)
        elif op == "2": 
            break

def exibir_detalhes_membro_selecionado():
    print("\n--- VISUALIZAR INTEGRALIDADE DO CADASTRO ---")
    termo = input("Digite a MATRICULA ou o CPF do membro: ").strip()
    encontrados = buscar_todas_pessoas_por_cpf_ou_matricula(termo)
    
    if not encontrados:
        print("Erro: Membro nao localizado.")
        return

    membro_selecionado = encontrados[0]

    if membro_selecionado.__class__.__name__ == "Funcionario":
        painel_acoes_criticas_funcionario(membro_selecionado)
    elif membro_selecionado.__class__.__name__ == "Aluno":
        exibir_ficha_aluno_completa(membro_selecionado)

def menu_banco_talentos():
    """Menu exclusivo para gestão do Banco de Talentos (Recrutamento)"""
    while True:
        print("\n" + "="*40)
        print("     FITTRACK - BANCO DE TALENTOS (RH)    ")
        print("="*40)
        print("1. Cadastrar Novo Candidato (Currículo)")
        print("2. Visualizar Candidatos / Reserva")
        print("3. Voltar")
        print("="*40)
        opcao = input("Opção: ").strip()

        if opcao == "1":
            print("\n--- CADASTRO DE CANDIDATO ---")
            nome = input("Nome Completo: ").strip()
            vaga = input("Cargo Pretendido (Ex: Recepcionista, Professor): ").strip()
            contato = input("Telefone/Contato: ").strip()
            experiencia = input("Resumo de Experiências / Observações: ").strip()
            
            candidato = {
                "nome": nome,
                "vaga_pretendida": vaga,
                "contato": contato,
                "experiencia": experiencia,
                "status_processo": "Triagem (Banco de Reserva)",
                "data_cadastro": datetime.now().strftime("%Y-%m-%d")
            }
            
            candidatos_cadastrados.append(candidato)
            print(f"\n✅ {nome} adicionado com sucesso ao Banco de Reservas para {vaga}!")
            salvar_dados_json()

        elif opcao == "2":
            if not candidatos_cadastrados:
                print("\n📭 O Banco de Talentos está vazio.")
                continue
                
            print("\n==================================================")
            print("         CANDIDATOS NO BANCO DE RESERVA           ")
            print("==================================================")
            for idx, cand in enumerate(candidatos_cadastrados, 1):
                print(f"{idx}. {cand['nome'].upper()}")
                print(f"   Vaga:    {cand['vaga_pretendida']}")
                print(f"   Contato: {cand['contato']}")
                print(f"   Resumo:  {cand['experiencia']}")
                print(f"   Status:  {cand['status_processo']} | Cadastrado em: {cand['data_cadastro']}")
                print("-" * 50)
            input("Pressione Enter para voltar...")
            
        elif opcao == "3":
            break

def menu_consultas():
    while True:
        print("\n================== PAINEL DE CONSULTAS / RH ==================")
        print("1. Listar todos | 2. Alunos | 3. Funcionarios | 4. Personais")
        print("5. Prestadores | 6. Buscar Ficha por CPF/Matrícula")
        print("7. BANCO DE TALENTOS (Recrutamento) | 8. Voltar")
        print("===============================================================")
        op = input("Opção: ").strip()
        todos = alunos_cadastrados + funcionarios_cadastrados + personais_cadastrados + prestadores_cadastrados

        if op == "1": formatar_tabela_membros(todos, "Geral")
        elif op == "2": formatar_tabela_membros(alunos_cadastrados, "Alunos")
        elif op == "3": formatar_tabela_membros(funcionarios_cadastrados, "Funcionarios")
        elif op == "4": formatar_tabela_membros(personais_cadastrados, "Personais")
        elif op == "5": formatar_tabela_membros(prestadores_cadastrados, "Prestadores")
        elif op == "6": exibir_detalhes_membro_selecionado()
        elif op == "7": menu_banco_talentos()
        elif op == "8": break
        
        if op in ["1", "2", "3", "4", "5", "6"]:
            input("\nPressione [ENTER] para continuar...")

def main():
    carregar_dados_json()
    
    # EXIGÊNCIA DE ACESSO: O programa só avança se passar pela tela de login
    usuario_logado = realizar_login()
    cargo_usuario = usuario_logado["cargo"]
    
    while True:
        print("\n" + "="*40)
        print("   SISTEMA FITTRACK - GESTÃO DE ACADEMIA   ")
        print("="*40)
        print("1. Cadastrar Aluno")
        print("2. Cadastrar Funcionario")
        print("3. Cadastrar Personal")
        print("4. Cadastrar Prestador/Terceirizado")
        print("5. Menu de Consultas / RH")
        print("6. Operação Finalizada com Sucesso.")
        print("="*40)
        opcao = input("Opcao: ").strip()
        
        # Bloqueio de Perfil: Apenas Dono e Recepção cadastram alunos
        if opcao == "1":
            if cargo_usuario in ["Dono", "Recepção"]:
                menu_cadastro_aluno()
            else:
                print("❌ Acesso Negado: Apenas a Recepção ou o Dono podem cadastrar alunos.")
                
        # Bloqueio de Perfil: Apenas Dono e RH cadastram funcionários/personais/prestadores
        elif opcao in ["2", "3", "4"]:
            if cargo_usuario in ["Dono", "RH"]:
                if opcao == "2": menu_cadastro_funcionario()
                elif opcao == "3": menu_cadastro_personal()
                elif opcao == "4": menu_cadastro_terceirizado()
            else:
                print(f"❌ Acesso Negado: Seu cargo ({cargo_usuario}) não tem permissão para alterar o quadro de funcionários.")
                
        elif opcao == "5":
            menu_consultas()
            
        elif opcao == "6":
            print("Operação finalizada com sucesso.")
            break

if __name__ == "__main__":
    main()