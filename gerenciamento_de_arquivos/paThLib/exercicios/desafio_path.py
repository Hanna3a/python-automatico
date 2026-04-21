from pathlib import Path

pasta = Path('scanner_segurança/resultados')
pasta.mkdir(exist_ok=True, parents=True)

arquivo1 = Path('scanner_segurança/resultados/baixa_prioridade.txt')
arquivo2 = Path('scanner_segurança/resultados/media_prioridade.txt')
arquivo3 = Path('scanner_segurança/resultados/alta_prioridade.txt')
arquivo1.touch()
arquivo2.touch()
arquivo3.touch()

arquivo3.write_text('ALERTA: Vulnerabilidade crítica encontrada!')
conteudo = arquivo3.read_text()

if arquivo3.exists() and arquivo3.is_file():
    print(f"{arquivo3.name} é um arquivo e existe.")
else:
    print(f"{arquivo3.name} não é um arquivo e não existe.")
    
print(conteudo)
arquivo1.unlink()
print(f"Arquivo {arquivo1.name} removido com sucesso!")