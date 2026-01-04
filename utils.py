from datetime import datetime, timedelta

def is_proximo_vencimento(validade, dias_alerta=7):
    hoje = datetime.now().date()
    return validade <= hoje + timedelta(days=dias_alerta)
