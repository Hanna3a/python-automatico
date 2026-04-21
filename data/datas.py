from datetime import datetime

# now = datetime.now()
# print(f" Dia {now.day} do {now.month} de {now.year}")

# print(f'{now.hour} horas e {now.minute} minutos')

# birthday = datetime(2000, 8, 3)
# print(f"Your birthday is in {birthday}")

# now = datetime.now()
# print(now.strftime("Hoje é dia %d do mês %m e do ano %Y."))
# print(now.strftime("Agora sâo %H e %M minutos "))

dates_str = "20/04/2025"
data_convertida = datetime.strptime(dates_str,"%d/%m/%Y")
print(data_convertida)