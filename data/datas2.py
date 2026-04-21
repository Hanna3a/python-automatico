from datetime import datetime, timedelta

# hoje = datetime.now()
# um_dia = timedelta(days=1)

# amanha = hoje + um_dia
# ontem = hoje - um_dia
# print(amanha, ontem)

# prazo = datetime(2026, 8, 3)
# hoje = datetime.now()

# if hoje > prazo:
#     print("Prazo vencido!")
# else:
#     print("Ainda está pendente!")

# now = datetime.now()
# future = datetime(2026, 9, 23)
# days_remaining = future - now
# print(days_remaining.days)

birthday = datetime(2026, 8, 3)
today = datetime.now()

if birthday > today:
    print("O aniversario ainda vai acontecer!")
elif birthday < today:
    print("O aniversario já conteceu!")
elif birthday.day == today.day and birthday.month == today.month:
    print("Hoje é o dia do seu aniversario!")