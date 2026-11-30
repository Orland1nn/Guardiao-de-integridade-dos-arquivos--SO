def comparar(referencia, atual):
    """Compara a referencia cadastrada com o estado atual do diretorio.

    Ambos sao dicts {caminho_relativo: hash}.
    """
    adicionados = sorted(set(atual) - set(referencia))
    removidos = sorted(set(referencia) - set(atual))

    modificados = []
    inalterados = []
    for caminho in sorted(set(referencia) & set(atual)):
        if referencia[caminho] != atual[caminho]:
            modificados.append((caminho, referencia[caminho], atual[caminho]))
        else:
            inalterados.append(caminho)

    return {
        "adicionados": adicionados,
        "removidos": removidos,
        "modificados": modificados,
        "inalterados": inalterados,
    }


def tem_alteracoes(resultado):
    return bool(
        resultado["adicionados"]
        or resultado["removidos"]
        or resultado["modificados"]
    )
