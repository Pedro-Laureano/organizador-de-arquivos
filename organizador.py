import argparse
import json
import shutil
from datetime import datetime
from pathlib import Path

CATEGORIAS = {
    "Imagens": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Documentos": {".pdf", ".docx", ".txt", ".xlsx", ".csv", ".pptx"},
    "Videos": {".mp4", ".mkv", ".mov"},
    "Musicas": {".mp3", ".wav", ".flac"},
    "Compactados": {".zip", ".rar", ".7z"},
    "Programas": {".exe", ".msi"},
}
INCOMPLETOS = {".crdownload", ".part", ".tmp"}
HISTORICO = ".organizador.json"


def categoria(arquivo):
    for nome, extensoes in CATEGORIAS.items():
        if arquivo.suffix.lower() in extensoes:
            return nome
    return "Outros"


def destino_livre(destino, ocupados):
    candidato, n = destino, 1
    while candidato.exists() or candidato in ocupados:
        candidato = destino.with_name(f"{destino.stem} ({n}){destino.suffix}")
        n += 1
    return candidato


def planejar(pasta):
    plano, ocupados = [], set()
    for arquivo in sorted(pasta.iterdir()):
        if (
            not arquivo.is_file()
            or arquivo.name.startswith(".")
            or arquivo.suffix.lower() in INCOMPLETOS
        ):
            continue
        data = datetime.fromtimestamp(arquivo.stat().st_mtime)
        destino = pasta / categoria(arquivo) / f"{data:%Y-%m}" / arquivo.name
        destino = destino_livre(destino, ocupados)
        ocupados.add(destino)
        plano.append((arquivo, destino))
    return plano


def ler_historico(pasta):
    caminho = pasta / HISTORICO
    return json.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else []


def salvar_historico(pasta, itens):
    (pasta / HISTORICO).write_text(
        json.dumps(itens, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def aplicar(pasta, plano):
    # Salva antes de mover: se o programa cair no meio, ainda dá para desfazer.
    novos = [[str(origem), str(destino)] for origem, destino in plano]
    salvar_historico(pasta, ler_historico(pasta) + novos)
    for origem, destino in plano:
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(origem, destino)


def desfazer(pasta):
    pendentes = []
    for origem, destino in reversed(ler_historico(pasta)):
        if not Path(destino).exists():
            continue
        if Path(origem).exists():
            print(f"Pulado, já existe: {origem}")
            pendentes.insert(0, [origem, destino])
            continue
        shutil.move(destino, origem)
    salvar_historico(pasta, pendentes)


def main():
    parser = argparse.ArgumentParser(description="Organiza arquivos por tipo e data.")
    parser.add_argument("pasta", type=Path)
    acao = parser.add_mutually_exclusive_group()
    acao.add_argument("--aplicar", action="store_true", help="move os arquivos")
    acao.add_argument("--desfazer", action="store_true", help="restaura os arquivos")
    args = parser.parse_args()

    pasta = args.pasta.resolve()
    if not pasta.is_dir():
        parser.error(f"pasta não encontrada: {pasta}")

    if args.desfazer:
        desfazer(pasta)
        return

    plano = planejar(pasta)
    for origem, destino in plano:
        print(f"{origem.name} -> {destino.relative_to(pasta)}")
    if args.aplicar:
        aplicar(pasta, plano)
    else:
        print("Simulação: nada foi movido. Use --aplicar para mover.")


if __name__ == "__main__":
    main()
