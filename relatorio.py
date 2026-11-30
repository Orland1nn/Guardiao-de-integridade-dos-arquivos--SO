def resumo_verificacao(analisados, resultado):
    return (
        "Verificação foi concluida com sucesso!\n\n"
        f"Arquivos Analisados: {analisados}\n"
        f"Arquivos Modificados: {len(resultado['modificados'])}\n"
        f"Arquivos Novos: {len(resultado['adicionados'])}\n"
        f"Arquivos Removidos: {len(resultado['removidos'])}\n"
    )


def detalhes_identificacao(resultado):
    """Retorna a lista de mensagens da operacao 'identificar'."""
    linhas = []

    for caminho, hash_original, hash_atual in resultado["modificados"]:
        linhas.append(
            f"O arquivo: {caminho} foi modificado\n"
            f"hash original: {hash_original}\n"
            f"hash atual:    {hash_atual}\n"
        )

    for caminho in resultado["inalterados"]:
        linhas.append(f"O arquivo: {caminho} não foi modificado!\n")

    for caminho in resultado["removidos"]:
        linhas.append(
            f"O arquivo: {caminho} não foi encontrado no diretório "
            "especificado. Pode ter sido movido ou removido.\n"
        )

    for caminho in resultado["adicionados"]:
        linhas.append(
            f"O arquivo: {caminho} foi criado recentemente, recomendo que "
            "ele seja cadastrado na referência.\n"
        )

    return linhas
