# Guardião de Integridade de Arquivos

Aplicação desenvolvida para a disciplina de Sistemas Operacionais (BCC5002, UTFPR Campo Mourão) com o objetivo de monitorar a integridade dos arquivos de um diretório utilizando hashes SHA-256. O sistema salva uma referência inicial em `dados/referencia.json`, detecta arquivos modificados, novos ou removidos em verificações futuras, registra o histórico em `logs/historico.log` e integra a execução via Shell Script em Linux.

## Instalação

O projeto foi feito em Python 3 usando apenas a biblioteca padrão, portanto não exige compilação nem instalação de bibliotecas externas. Basta ter `python3` e `bash` disponíveis no Linux e dar permissão de execução ao script antes do primeiro uso:

```bash
chmod +x guardiao.sh
```

## Execução

Os comandos podem ser executados pelo script `guardiao.sh` ou diretamente pelo `main.py`. Caso o diretório não seja informado, a aplicação utiliza o diretório padrão `testes/arquivos`.

```bash
./guardiao.sh cadastrar ./testes/arquivos
./guardiao.sh verificar ./testes/arquivos
./guardiao.sh identificar ./testes/arquivos
```

Também é possível rodar diretamente com Python:

```bash
python3 main.py cadastrar ./testes/arquivos
python3 main.py verificar ./testes/arquivos
python3 main.py identificar ./testes/arquivos
```

## Códigos de saída

O programa principal (`main.py`) e o Shell Script (`guardiao.sh`) utilizam os mesmos códigos de retorno:

| Código | Situação |
| :---: | :--- |
| `0` | Execução concluída sem alterações (ou cadastro realizado com sucesso) |
| `1` | Alterações detectadas no diretório monitorado |
| `2` | Erro durante a execução (diretório inexistente, arquivo inacessível, referência ausente ou operação inválida) |

## Testes

Execute os testes em um diretório próprio do projeto (como `testes/dinamico`, já ignorado pelo Git) para não afetar arquivos do sistema operacional:

1. Crie o diretório e alguns arquivos de teste e cadastre a referência inicial (esperado código `0`):

```bash
mkdir -p testes/dinamico/sub
echo "conteudo inicial" > testes/dinamico/arq1.txt
echo "outro arquivo" > testes/dinamico/sub/arq2.txt
./guardiao.sh cadastrar testes/dinamico
```

2. Verifique a integridade sem fazer alterações (esperado código `0`):

```bash
./guardiao.sh verificar testes/dinamico
echo $?
```

3. Modifique um arquivo, crie um novo e remova outro, verificando em seguida (esperado código `1` com listagem dos arquivos afetados):

```bash
echo "conteudo alterado" > testes/dinamico/arq1.txt
echo "arquivo novo" > testes/dinamico/novo.txt
rm testes/dinamico/sub/arq2.txt
./guardiao.sh verificar testes/dinamico
echo $?
```

4. Teste situações de erro, como diretório inexistente ou arquivo sem permissão de leitura (esperado código `2`):

```bash
./guardiao.sh verificar testes/nao_existe
echo $?

chmod 000 testes/dinamico/arq1.txt
./guardiao.sh verificar testes/dinamico
echo $?
chmod 644 testes/dinamico/arq1.txt
```

5. Confira os registros de data, horário e resultado em `logs/historico.log`:

```bash
cat logs/historico.log
```

## Segurança da referência inicial

A referência salva em `dados/referencia.json` é preservada durante as verificações para garantir que todas as comparações sejam feitas em relação ao estado originalmente cadastrado. Como o cálculo de hash detecta mudanças nos arquivos mas não impede que a própria referência seja alterada por terceiros com acesso de escrita, a aplicação restringe o arquivo de referência para permissão `0600` no Linux, mantendo acesso apenas ao usuário proprietário.
