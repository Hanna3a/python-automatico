from datetime import datetime, timedelta

hoje = datetime.now()
fim_ano = datetime(hoje.year, 12, 31)

dias_restantes = fim_ano - hoje
print(f"faltam {dias_restantes.days} para o final do ano.")