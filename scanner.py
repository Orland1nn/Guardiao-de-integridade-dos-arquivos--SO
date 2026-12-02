import os
from pathlib import Path

from hasher import calcular_hash


def varrer_diretorio(diretorio):
    """Percorre recursivamente o diretorio e calcula os hashes dos arquivos."""
    base = Path(diretorio)

    if not base.exists():
        raise FileNotFoundError(f"Diretório não encontrado: {base}")
    if not base.is_dir():
        raise NotADirectoryError(f"O caminho não é um diretório: {base}")

    hashes = {}
    erros = []

    def _registrar_erro_walk(erro):
        caminho_erro = Path(erro.filename) if erro.filename else base
        try:
            relativo = caminho_erro.relative_to(base).as_posix()
        except ValueError:
            relativo = str(caminho_erro)
        erros.append((relativo or ".", str(erro)))

    for dirpath, dirnames, filenames in os.walk(base, onerror=_registrar_erro_walk):
        dirnames.sort()
        for nome in sorted(filenames):
            caminho = Path(dirpath) / nome
            if not caminho.is_file() and not caminho.is_symlink():
                continue

            relativo = caminho.relative_to(base).as_posix()
            try:
                hashes[relativo] = calcular_hash(caminho)
            except OSError as erro:
                erros.append((relativo, str(erro)))

    return dict(sorted(hashes.items())), erros