
#!/bin/bash

# Verifica se os argumentos foram informados
if [ "$#" -ne 2 ]; then
    echo "Uso: ./guardiao.sh <cadastrar|verificar> <diretorio>"
    exit 2
fi

OPERACAO="$1"
DIRETORIO="$2"

# Verifica se a operacao e valida
case "$OPERACAO" in
    cadastrar|verificar)
        ;;
    *)
        echo "Operacao invalida!"
        echo "Use: cadastrar ou verificar"
        exit 2
        ;;
esac

# Executa a aplicacao Python
python3 "$(dirname "$0")/main.py" "$OPERACAO" "$DIRETORIO"
RESULTADO=$?

# Interpreta o resultado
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
