#!/bin/bash

# Verifica se a operacao foi informada (diretorio é opcional)
if [ "$#" -lt 1 ] || [ "$#" -gt 2 ]; then
    echo "Uso: ./guardiao.sh <cadastrar|verificar|identificar> [diretorio]"
    exit 2
fi

OPERACAO="$1"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Verifica se a operacao e valida
case "$OPERACAO" in
    cadastrar|verificar|identificar)
        ;;
    *)
        echo "Operacao invalida!"
        echo "Use: cadastrar, verificar ou identificar"
        exit 2
        ;;
esac

# Executa a aplicacao Python (com ou sem diretorio explicito)
if [ "$#" -eq 2 ]; then
    python3 "$SCRIPT_DIR/main.py" "$OPERACAO" "$2"
else
    python3 "$SCRIPT_DIR/main.py" "$OPERACAO"
fi
RESULTADO=$?

# Interpreta o codigo de retorno
if [ "$OPERACAO" = "cadastrar" ]; then
    if [ "$RESULTADO" -eq 0 ]; then
        echo "Cadastro da referencia concluido."
    else
        echo "Erro ao cadastrar a referencia."
    fi
    exit "$RESULTADO"
fi

case "$RESULTADO" in
    0)
        echo "Nenhuma alteracao detectada."
        ;;
    1)
        echo "Atencao: alteracoes detectadas."
        ;;
    *)
        echo "Erro durante a verificacao."
        exit 2
        ;;
esac

exit "$RESULTADO"
