def resumo_verificacao(analisados, resultado):
    return (
        "Verificação concluída.\n\n"
        f"Arquivos analisados: {analisados}\n"
        f"Arquivos modificados: {len(resultado['modificados'])}\n"
        f"Arquivos novos: {len(resultado['adicionados'])}\n"
        f"Arquivos removidos: {len(resultado['removidos'])}\n"
    )


def detalhes_verificacao(resultado):
    """Formata a lista organizada dos arquivos afetados na verificacao."""
    secoes = []

    if resultado["modificados"]:
        itens = "\n".join(f"  - {caminho}" for caminho, _, _ in resultado["modificados"])
        secoes.append(f"Arquivos modificados:\n{itens}")

    if resultado["adicionados"]:
        itens = "\n".join(f"  - {caminho}" for caminho in resultado["adicionados"])
        secoes.append(f"Arquivos novos:\n{itens}")

    if resultado["removidos"]:
        itens = "\n".join(f"  - {caminho}" for caminho in resultado["removidos"])
        secoes.append(f"Arquivos removidos:\n{itens}")

    return "\n\n".join(secoes)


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
