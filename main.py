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
    """Varre o diretorio e registra os arquivos cujo hash falhou."""
    hashes, erros = varrer_diretorio(diretorio)
    for caminho, erro in erros:
        logger.registrar(f"Erro ao calcular a hash, do caminho: {caminho} ({erro})\n")
    return hashes


def cadastrar(diretorio):
    storage.criar_referencia_vazia()
    atual = _varrer(diretorio)
    existentes = storage.carregar_referencia(diretorio)

    for caminho, hash_arquivo in atual.items():
        if caminho not in existentes:
            existentes[caminho] = hash_arquivo
            print(f"O arquivo: {caminho}\nCom a HASH: {hash_arquivo}\n"
                  "Foi cadastrada com sucesso!!\n")
        else:
            print(f"O arquivo: {caminho}\nCom a HASH: {hash_arquivo}\n"
                  "Já foi cadastrada!\n")

    storage.salvar_referencia(diretorio, existentes)
    return SEM_ALTERACOES


def verificar(diretorio):
    logger.iniciar_log("Verificar Integridade", diretorio)

    if not storage.referencia_existe():
        logger.registrar("Erro ao abrir o arquivo de referência\n"
                         "Encerrando o programa!!!\n")
        return ERRO_EXECUCAO

    atual = _varrer(diretorio)
    referencia = storage.carregar_referencia(diretorio)
    resultado = diff.comparar(referencia, atual)

    logger.registrar(relatorio.resumo_verificacao(len(atual), resultado))

    if not referencia:
        logger.registrar("Arquivo de referencias está vazio!!!\n")
        return SEM_ALTERACOES
    if diff.tem_alteracoes(resultado):
        logger.registrar("Alterações detectadas!!!\n")
        return ALTERACOES_DETECTADAS

    logger.registrar("Não houve alterações!!!\n")
    return SEM_ALTERACOES


def identificar(diretorio):
    logger.iniciar_log("Identificar Alterações", diretorio)

    if not storage.referencia_existe():
        logger.registrar("Erro ao abrir o arquivo de referência\n"
                         "Encerrando o programa!!!\n")
        return ERRO_EXECUCAO

    atual = _varrer(diretorio)
    referencia = storage.carregar_referencia(diretorio)

    if not referencia:
        logger.registrar("A referência não tem nenhum conteudo cadastrado!\n")

    resultado = diff.comparar(referencia, atual)
    for mensagem in relatorio.detalhes_identificacao(resultado):
        logger.registrar(mensagem)

    return SEM_ALTERACOES


OPERACOES = {
    "cadastrar": cadastrar,
    "verificar": verificar,
    "identificar": identificar,
}


def main(argv):
    if len(argv) < 2:
        print("Utilize: python3 main.py <cadastrar|verificar|identificar> [diretorio]")
        return ERRO_EXECUCAO

    operacao = argv[1]
    diretorio = Path(argv[2]) if len(argv) > 2 else DIRETORIO_PADRAO

    if not diretorio.is_dir():
        print(f"ERRO: O diretorio: {diretorio} não existe\n")
        return ERRO_EXECUCAO

    if operacao not in OPERACOES:
        print("A operação espeficicada não existe ou foi escrita incorretamente!")
        return ERRO_EXECUCAO

    try:
        return OPERACOES[operacao](diretorio)
    finally:
        logger.encerrar_log()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
