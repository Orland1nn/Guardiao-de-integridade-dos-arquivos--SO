import json
import os
from pathlib import Path

from config import ARQUIVO_REFERENCIA, DIRETORIO_DADOS


def referencia_existe():
    return ARQUIVO_REFERENCIA.exists()


def _proteger_arquivo_referencia():
    """Restringe permissoes do arquivo de referencia ao dono em sistemas POSIX."""
    if os.name == "posix" and ARQUIVO_REFERENCIA.exists():
        os.chmod(ARQUIVO_REFERENCIA, 0o600)


def criar_referencia_vazia():
    """Garante a existencia do arquivo de referencia JSON."""
    DIRETORIO_DADOS.mkdir(parents=True, exist_ok=True)
    if not ARQUIVO_REFERENCIA.exists():
        ARQUIVO_REFERENCIA.write_text("{}", encoding="utf-8")
        _proteger_arquivo_referencia()


def _carregar_tudo():
    with open(ARQUIVO_REFERENCIA, "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read().strip()
    if not conteudo:
        return {}
    dados = json.loads(conteudo)
    if not isinstance(dados, dict):
        raise ValueError("Formato inválido no arquivo de referência.")
    return dados


def diretorio_cadastrado(diretorio):
    """Indica se o diretorio ja possui referencia salva."""
    if not referencia_existe():
        return False
    chave = str(Path(diretorio).resolve())
    return chave in _carregar_tudo()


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
    _proteger_arquivo_referencia()
