#Ana Carolina 08/04/2026
from datetime import datetime, timedelta

hoje = datetime.now()
data_evento = input("Digite a data do evento(ex:d/m/y):")

try:
    data_convertida = datetime.strptime(data_evento, "%d/%m/%Y")
    dias_f = data_convertida - hoje

    if hoje.date() == data_convertida.date():
        print("O evento é hoje.")
    elif  hoje > data_convertida:
        print("O evento já passou.")

    elif hoje < data_convertida:
        print(f" o evento ainda não aconteceu e faltam {dias_f.days} dias para acontecer.")
except ValueError:
    print("Formato de data inválido! Use d/m/y.")
    



