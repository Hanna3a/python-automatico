from datetime import datetime, timedelta

data_fabricacao = input("Digite a data de fabricação do profuto(ex: d/m/y):")
data_fabricacao = datetime.strptime(data_fabricacao, "%d/%m/%Y")
vencimento = data_fabricacao + timedelta(days=180)
hoje = datetime.now()

print(vencimento.strftime("A data de vencimento é dia %d/%m/%Y"))

if hoje.date() == vencimento.date():
    print('O produto vence hoje!')
elif hoje > vencimento:
    print('O produto venceu!')
elif hoje < vencimento:
    print('O produto ainda não venceu!')