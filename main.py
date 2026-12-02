import json
import sys
from pathlib import Path

import diff
import logger
import relatorio
import storage
from config import (
    ALTERACOES_DETECTADAS,
    DIRETORIO_PADRAO,
    ERRO_EXECUCAO,
    SEM_ALTERACOES,
)
from scanner import varrer_diretorio


def _varrer(diretorio):
    """Varre o diretorio e registra os arquivos cujo acesso ou hash falhou."""
    hashes, erros = varrer_diretorio(diretorio)
    for caminho, erro in erros:
        logger.registrar(f"Erro ao acessar o caminho '{caminho}': {erro}\n")
    return hashes, erros


def _preparar_comparacao(diretorio):
    """Valida referencia cadastrada e varre o diretorio atual."""
    if not storage.referencia_existe() or not storage.diretorio_cadastrado(diretorio):
        logger.registrar(
            "Erro: nenhuma referência cadastrada para este diretório.\n"
            "Execute a operação 'cadastrar' antes de verificar.\n"
        )
        return None, None, ERRO_EXECUCAO

    atual, erros = _varrer(diretorio)
    if erros:
        logger.registrar(
            "Erro: não foi possível ler todos os arquivos durante a verificação.\n"
        )
        return None, None, ERRO_EXECUCAO

    referencia = storage.carregar_referencia(diretorio)
    return referencia, atual, None


def cadastrar(diretorio):
    storage.criar_referencia_vazia()
    atual, erros = _varrer(diretorio)
    if erros:
        logger.registrar("Erro ao acessar arquivos durante o cadastro da referência.\n")
        return ERRO_EXECUCAO

    existentes = storage.carregar_referencia(diretorio)

    for caminho, hash_arquivo in atual.items():
        if caminho not in existentes:
            existentes[caminho] = hash_arquivo
            print(
                f"O arquivo: {caminho}\nCom a HASH: {hash_arquivo}\n"
                "Foi cadastrado com sucesso!!\n"
            )
        else:
            print(
                f"O arquivo: {caminho}\nCom a HASH: {hash_arquivo}\n"
                "Já foi cadastrado!\n"
            )

    storage.salvar_referencia(diretorio, existentes)
    logger.registrar(
        f"Cadastro concluído. Arquivos armazenados na referência: {len(existentes)}\n"
    )
    return SEM_ALTERACOES


def verificar(diretorio):
    referencia, atual, codigo_erro = _preparar_comparacao(diretorio)
    if codigo_erro is not None:
        return codigo_erro

    resultado = diff.comparar(referencia, atual)
    logger.registrar(relatorio.resumo_verificacao(len(atual), resultado))

    if diff.tem_alteracoes(resultado):
        detalhes = relatorio.detalhes_verificacao(resultado)
        if detalhes:
            logger.registrar(detalhes + "\n")
        logger.registrar("Alterações detectadas!\n")
        return ALTERACOES_DETECTADAS

    logger.registrar("Nenhuma alteração detectada.\n")
    return SEM_ALTERACOES


def identificar(diretorio):
    referencia, atual, codigo_erro = _preparar_comparacao(diretorio)
    if codigo_erro is not None:
        return codigo_erro

    resultado = diff.comparar(referencia, atual)
    mensagens = relatorio.detalhes_identificacao(resultado)
    if not mensagens:
        logger.registrar("Nenhum arquivo encontrado no diretório e na referência.\n")
    else:
        for mensagem in mensagens:
            logger.registrar(mensagem)

    return ALTERACOES_DETECTADAS if diff.tem_alteracoes(resultado) else SEM_ALTERACOES


OPERACOES = {
    "cadastrar": cadastrar,
    "verificar": verificar,
    "identificar": identificar,
}

NOMES_OPERACOES = {
    "cadastrar": "Cadastrar Referência",
    "verificar": "Verificar Integridade",
    "identificar": "Identificar Alterações",
}


def main(argv):
    if len(argv) < 2:
        print("Utilize: python3 main.py <cadastrar|verificar|identificar> [diretorio]")
        return ERRO_EXECUCAO

    operacao = argv[1]
    diretorio = Path(argv[2]) if len(argv) > 2 else DIRETORIO_PADRAO

    if operacao not in OPERACOES:
        print("A operação especificada não existe ou foi escrita incorretamente!")
        return ERRO_EXECUCAO

    codigo = ERRO_EXECUCAO
    try:
        logger.iniciar_log(NOMES_OPERACOES[operacao], diretorio)

        if not diretorio.is_dir():
            logger.registrar(
                f"ERRO: O diretório '{diretorio}' não existe ou não é um diretório.\n"
            )
            return ERRO_EXECUCAO

        codigo = OPERACOES[operacao](diretorio)
        return codigo
    except (OSError, ValueError, json.JSONDecodeError) as erro:
        logger.registrar(f"ERRO durante a execução: {erro}\n")
        codigo = ERRO_EXECUCAO
        return codigo
    finally:
        logger.encerrar_log(codigo)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
