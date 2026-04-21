from pathlib import Path
for arquivo in Path('dados/entrada').glob('*'):
    print(arquivo.stem)