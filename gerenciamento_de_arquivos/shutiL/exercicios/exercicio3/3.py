from pathlib import Path
import shutil

shutil.unpack_archive("arquivos_secretos.zip", "extraido")

extraidos = Path('extraido')
for arquivo in extraidos.iterdir():
    print(arquivo.stem)