from pathlib import Path

# caminho = Path("arquivinho.txt")
# caminho_absoluto = caminho.absolute()
# print(caminho_absoluto)

# caminho_absoluto = Path(r"C:\Users\novai\OneDrive\Documentos\arquivinho2.txt")

# caminho = Path("arquivinho.txt")
# if caminho.exists():
#     print('Existe!')
# else:
#     print('Não existe!')

# caminho = Path("pastinha")

# if caminho.is_file():
#     print("É um arquivo!")
# elif caminho.is_dir():
#     print('É uma pasta')
    
# nova_pasta = Path('NovaPasta/outraPasta/maisUmaPasta')
# nova_pasta.mkdir(exist_ok=True, parents=True)

# arquivinho = Path('arquivinho.txt')
# novapasta = Path('pasta')

# #arquivinho.unlink()
# novapasta.rmdir()

# arquivinho = Path('arquivinho.txt')
# print(arquivinho.read_text())

# arquivinho = Path('arquivinho.txt')
# arquivinho.write_text('amoeba!', encoding='utf-8')

# pasta1 = Path('pasta')
# for arquivo in pasta1.iterdir():
#     print(arquivo)

# pasta1 = Path('pasta')
# for arquivo in pasta1.glob('*.txt'):
#     print(arquivo)

# caminho = Path('pasta/a.html')
# print(caminho)
# print(caminho.name)
# print(caminho.stem)
# print(caminho.suffix)

arquivo = Path('meu_arquivo.txt')
arquivo.touch()