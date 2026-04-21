from datetime import datetime

now = datetime.now()

def assinatura(name):
    print(now.strftime(f"Assinatura gerada por {nome} em %d de %h de %Y as %H:%M"))
nome = input("Digite seu nome:")
assinatura(nome)