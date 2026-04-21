from datetime import datetime

now = datetime.now()
date = now.month
meses_restantes = 13 - date
print(f"Hoje é o {date}º do ano. Ainda faltam {meses_restantes} meses para terminar o ano.")