
chave = input('Digite a palavra chave(Ex:ERROR, INFO, WARSING):')

with open('acesso.log', encoding='utf-8') as arquivo:
    for linha in arquivo.readlines():
        if chave.upper() in linha:
            print(linha)
        
    