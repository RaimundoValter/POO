from datetime import datetime

class RH:
    @staticmethod
    def validar_compatibilidade_jornada(tipo_contrato, horario_entrada, horario_saida):
        """
        Método utilitário para o main.py chamar antes de salvar o cadastro.
        Retorna (True, "") ou (False, "Mensagem de Erro").
        """
        try:
            fmt = "%H:%M"
            t_entrada = datetime.strptime(horario_entrada, fmt)
            t_saida = datetime.strptime(horario_saida, fmt)
            
            # Tratamento básico para jornadas que passam da meia-noite
            if t_saida < t_entrada:
                horas_brutas = ((t_saida - t_entrada).total_seconds() + 86400) / 3600
            else:
                horas_brutas = (t_saida - t_entrada).total_seconds() / 3600

            if tipo_contrato == "ESTAGIARIO" and horas_brutas > 4.0:
                return False, f"Jornada de {horas_brutas:.1f}h excede o limite legal de 4 horas diárias para este perfil."
            
            if tipo_contrato == "CLT" and horas_brutas == 8.0:
                return False, "Jornada inválida. Para trabalhar 8h líquidas, o intervalo de almoço (1h) deve estar somado ao horário de saída (Total: 9h de turno)."
                
            return True, ""
        except Exception:
            return False, "Formato de horário inválido."

    def registrar_ponto(self, funcionario, horas_trabalhadas):
        status = getattr(funcionario, 'status', 'Ativo')
        nome = getattr(funcionario, 'nome', 'Funcionário')
        tipo_contrato = getattr(funcionario, 'tipo_contrato', 'CLT')

        if "Demitido" in status:
            print(f"ERRO RH: Não é possível registrar ponto de {nome}. Funcionário desligado.")
            return

        if not hasattr(funcionario, 'horas_acumuladas'):
            funcionario.horas_acumuladas = 0
        if not hasattr(funcionario, 'banco_folgas'):
            funcionario.banco_folgas = 0

        if tipo_contrato == "ESTAGIARIO" and horas_trabalhadas > 4:
            print(f"ALERTA RH: O estagiário {nome} não pode trabalhar mais de 4 horas por dia!")
            funcionario.horas_acumuladas += 4
            return

        if tipo_contrato == "CLT":
            if horas_trabalhadas > 8:
                horas_extras = horas_trabalhadas - 8
                funcionario.horas_acumuladas += horas_extras
                print(f"RH: {nome} realizou {horas_extras}h extras hoje.")
                
                if funcionario.horas_acumuladas >= 8:
                    funcionario.banco_folgas += 1
                    funcionario.horas_acumuladas -= 8
                    print(f"NOTIFICAÇÃO RH: {nome} acumulou 8h extras e ganhou 1 folga no banco.")
            else:
                print(f"RH: Ponto registrado normalmente para {nome} ({horas_trabalhadas}h trabalhadas).")

    def aplicar_advertencia(self, funcionario, motivo):
        status = getattr(funcionario, 'status', 'Ativo')
        nome = getattr(funcionario, 'nome', 'Funcionário')

        if "Demitido" in status:
            print(f"ERRO RH: Não é possível aplicar advertência. {nome} já está desligado.")
            return

        if not hasattr(funcionario, 'advertencias'):
            funcionario.advertencias = 0
            
        funcionario.advertencias += 1
        print(f"NOTIFICAÇÃO RH: Advertência escrita aplicada a {nome}. Motivo: {motivo}. Total: {funcionario.advertencias}/3")
        
        if funcionario.advertencias >= 3:
            funcionario.status = "Demitido - Justa Causa"
            print(f"🚨🚨 ALERTA MÁXIMO RH: O funcionário {nome} foi DEMITIDO POR JUSTA CAUSA devido ao acúmulo de 3 advertências escritas!")

    def calcular_fgts(self, funcionario):
        nome = getattr(funcionario, 'nome', 'Funcionário')
        tipo_contrato = getattr(funcionario, 'tipo_contrato', 'CLT')
        salario_base = getattr(funcionario, 'salario_base', 0.0)
        data_adm_str = getattr(funcionario, 'data_contratacao', getattr(funcionario, 'data_admissao', None))

        if tipo_contrato != "CLT":
            return f"Funcionário {nome} é {tipo_contrato}. Não possui direito ao recolhimento de FGTS."
            
        fgts_mensal = salario_base * 0.08
        
        if not data_adm_str:
            data_adm_str = datetime.now().strftime("%Y-%m-%d")

        try:
            data_admissao = datetime.strptime(data_adm_str, "%Y-%m-%d")
        except ValueError:
            data_admissao = datetime.now()

        data_atual = datetime.now()
        dias_trabalhados = (data_atual - data_admissao).days
        meses_trabalhados = max(1, dias_trabalhados // 30)
        
        fgts_acumulado = fgts_mensal * meses_trabalhados
        
        print(f"--- EXTRATO FGTS: {nome} ---")
        print(f"Depósito Mensal (8%): R$ {fgts_mensal:.2f}")
        print(f"Tempo de Contribuição: {meses_trabalhados} meses")
        print(f"Saldo Total Estimado em Conta FGTS: R$ {fgts_acumulado:.2f}")
        return fgts_acumulado

    def gerenciar_sobre_aviso(self, funcionario, status):
        f_status = getattr(funcionario, 'status', 'Ativo')
        tipo_contrato = getattr(funcionario, 'tipo_contrato', 'CLT')

        if "Demitido" in f_status or tipo_contrato == "ESTAGIARIO":
            print(f"ERRO RH: Estagiários ou funcionários demitidos não entram em regime de sobre-aviso.")
            return
        funcionario.sobre_aviso = status

    def calcular_direito_ferias(self, funcionario, vendeu_ferias=False):
        status = getattr(funcionario, 'status', 'Ativo')
        nome = getattr(funcionario, 'nome', 'Funcionário')
        tipo_contrato = getattr(funcionario, 'tipo_contrato', 'CLT')
        salario_base = getattr(funcionario, 'salario_base', 0.0)
        data_adm_str = getattr(funcionario, 'data_contratacao', getattr(funcionario, 'data_admissao', None))

        if "Demitido" in status:
            print("Funcionário já desligado da empresa.")
            return 0

        if not data_adm_str:
            data_adm_str = datetime.now().strftime("%Y-%m-%d")

        try:
            data_admissao = datetime.strptime(data_adm_str, "%Y-%m-%d")
        except ValueError:
            data_admissao = datetime.now()

        data_atual = datetime.now()
        dias_trabalhados = (data_atual - data_admissao).days
        
        print(f"--- ANÁLISE DE FÉRIAS: {nome} ---")
        print(f"Tempo de casa: {dias_trabalhados} dias.")
        
        if dias_trabalhados >= 365:
            print("Status Férias: Direito a férias adquirido (Período Aquisitivo Completo).")
            
            if tipo_contrato == "CLT":
                if vendeu_ferias:
                    dias_descanso = 20
                    dias_vendidos = 10
                    valor_abono = (salario_base / 30) * 10
                    valor_abono_com_terco = valor_abono + (valor_abono / 3)
                    
                    print(f"Opção Escolhida: Venda de 1/3 das férias (Abono Pecuniário).")
                    print(f"   Dias de descanso: {dias_descanso} dias.")
                    print(f"   Dias vendidos: {dias_vendidos} dias.")
                    print(f"   Valor extra a receber pelas férias vendidas: R$ {valor_abono_com_terco:.2f}")
                    return dias_descanso
                else:
                    print("Opção Escolhida: Tirar os 30 dias completos de descanso.")
                    return 30
            else:
                print("Contrato de Estágio: Direito a 30 dias de recessos (Não permite venda).")
                return 30
        else:
            dias_restantes = 365 - dias_trabalhados
            print(f"Status Férias: Em período aquisitivo. Faltam {dias_restantes} dias para o direito.")
            return 0

    def gerar_escala(self, funcionario, dias_semana):
        status = getattr(funcionario, 'status', 'Ativo')
        nome = getattr(funcionario, 'nome', 'Funcionário')
        h_entrada = getattr(funcionario, 'horario_entrada', '00:00')
        h_saida = getattr(funcionario, 'horario_saida', '00:00')

        if "Demitido" in status:
            return
        print(f"ESCALA DE TRABALHO DE {nome.upper()}:")
        print(f"Dias da Semana: {dias_semana}")
        print(f"Turno: {h_entrada} às {h_saida}")