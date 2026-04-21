#Ana carolina 13/04/26
import shutil
from pathlib import Path
# shutil.copy2("arquivinho.txt", "backup/arquivinho_backup.txt")

# shutil.copytree("meus_arquivos", "meus_arquivos_backup", dirs_exist_ok=True)

# arquivo_teste = Path('arquivo_teste.txt')
# shutil.move(arquivo_teste, 'meus_arquivos') ou
# shutil.move('arquivo_teste.txt', 'meus_arquivos')

#shutil.rmtree('lixo', ignore_errors=True)

# shutil.make_archive('meus_arquivos', 'zip', 'meus_arquivos')

# shutil.unpack_archive('meus_arquivos.zip', 'arquivos')

arquivos = Path('Aquivos')
arquivos_backup = Path('arquivos_backup')

if  not arquivos_backup.exists():
    arquivos_backup.mkdir()

shutil.copytree('arquivos', 'arquivos_backup')