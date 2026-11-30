import json
from pathlib import Path

from config import ARQUIVO_REFERENCIA, DIRETORIO_DADOS


def referencia_existe():
    return ARQUIVO_REFERENCIA.exists()


def criar_referencia_vazia():
    """Equivale a criar o referencias.txt quando ele nao existe."""
    DIRETORIO_DADOS.mkdir(parents=True, exist_ok=True)
    if not ARQUIVO_REFERENCIA.exists():
        ARQUIVO_REFERENCIA.write_text("{}", encoding="utf-8")


def _carregar_tudo():
    with open(ARQUIVO_REFERENCIA, "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read().strip()
    return json.loads(conteudo) if conteudo else {}


def carregar_referencia(diretorio):
    """Retorna {caminho_relativo: hash} cadastrado para o diretorio."""
    chave = str(Path(diretorio).resolve())
    return _carregar_tudo().get(chave, {})


def salvar_referencia(diretorio, hashes):
    """Grava os hashes do diretorio sem apagar o de outros diretorios."""
    DIRETORIO_DADOS.mkdir(parents=True, exist_ok=True)
    tudo = _carregar_tudo() if ARQUIVO_REFERENCIA.exists() else {}
    tudo[str(Path(diretorio).resolve())] = hashes

    with open(ARQUIVO_REFERENCIA, "w", encoding="utf-8") as arquivo:
        json.dump(tudo, arquivo, indent=2, ensure_ascii=False, sort_keys=True)
