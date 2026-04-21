#15/04/2026 Ana carolina
from datetime import datetime
agora = datetime.now()

with open('relatorio.txt', 'a', encoding='utf-8') as arquivo:
    arquivo.write('Estou aprendendo Python\n')
    arquivo.write(agora.strftime('%d/%m/%Y %H:%M'))
    