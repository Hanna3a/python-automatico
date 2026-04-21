#16/04/2026 Ana Carolina
from datetime import datetime, timedelta
from pathlib import Path 
import shutil

organizador = Path("organizador.zip")
shutil.unpack_archive(organizador, "organizador2")

arquivos_contagem = 0
extensoes_encontradas = set()

def organizador_tipo(arquivo, nome_pasta):
    global arquivos_contagem
    
    caminho = Path('organizador2')
    nova_pasta = caminho/nome_pasta
    nova_pasta.mkdir(parents=True, exist_ok=True)
    shutil.move(arquivo, nova_pasta)
    
    with open('registro.log', 'a', encoding='utf-8') as log:
        data_hora = datetime.now().strftime('%d/%m/%Y %H:%M')
        log.write(f"{data_hora} Arquivo: {arquivo} | Destino: {nome_pasta}\n")
    
    
    arquivos_contagem += 1
    
for arquivo in Path('organizador2').iterdir():
    if arquivo.is_file():
        
        extensao = arquivo.suffix.lower()
        extensoes_encontradas.add(extensao)
        
        if extensao == '.png':
            organizador_tipo(arquivo, 'Imagens')
        elif extensao == '.docx':
            organizador_tipo(arquivo, 'documentos_word')
        elif extensao == '.xlsx':
            organizador_tipo(arquivo, 'Planilhas')
        elif extensao == '.pdf':
            organizador_tipo(arquivo, 'PDFS')
        elif extensao == '.txt':
            organizador_tipo(arquivo, 'Textos')
        elif extensao == '.jpg':
            organizador_tipo(arquivo, 'Fotos')


print(f"Organização concluida!\nTotal de arquivos: {arquivos_contagem}\nTipos de arquivos encontrados: {extensoes_encontradas}")