from datetime import datetime

from config import ARQUIVO_LOG, DESCRICAO_CODIGOS, DIRETORIO_LOGS

_arquivo_log = None


def iniciar_log(operacao, diretorio):
    """Cria a pasta de logs e escreve o cabecalho da execucao."""
    global _arquivo_log
    encerrar_log()
    DIRETORIO_LOGS.mkdir(parents=True, exist_ok=True)
    _arquivo_log = open(ARQUIVO_LOG, "a", encoding="utf-8")

    agora = datetime.now()
    _arquivo_log.write(
        "========================================\n"
        "LOG - GUARDIAO DE INTEGRIDADE\n"
        f"Data: {agora:%d/%m/%Y}\n"
        f"Horario: {agora:%H:%M:%S}\n"
        f"Operacao: {operacao}\n"
        f"Diretorio: {diretorio}\n"
        "========================================\n\n"
    )


def registrar(mensagem):
    """Mostra a mensagem no terminal e grava no log."""
    print(mensagem)
    if _arquivo_log:
        _arquivo_log.write(mensagem + "\n")
        _arquivo_log.flush()


def encerrar_log(codigo_saida=None):
    """Registra o resultado final da execucao e fecha o arquivo de log."""
    global _arquivo_log
    if _arquivo_log:
        if codigo_saida is not None:
            descricao = DESCRICAO_CODIGOS.get(codigo_saida, "resultado desconhecido")
            _arquivo_log.write(f"Resultado ({codigo_saida}): {descricao}\n\n")
        _arquivo_log.close()
        _arquivo_log = None
