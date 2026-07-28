# Análise Financeira com Python

Projeto desenvolvido para o desafio prático da disciplina **Análise de Dados e Inteligência de Negócios com IA**, da Faculdade de Tecnologia Rocketseat.

## Objetivo

O projeto simula uma análise de transações da fintech fictícia ClearBank. A solução lê um arquivo CSV, valida e limpa os registros, calcula métricas financeiras mensais, identifica movimentações potencialmente suspeitas e exporta o resultado em JSON.

## Arquivos

- `analise_financeira.ipynb`: notebook principal, desenvolvido com módulos nativos do Python.
- `transacoes.csv`: base de testes com registros válidos e inválidos.
- `relatorio.json`: relatório gerado automaticamente pelo notebook.
- `grafico.png`: gráfico do saldo mensal.
- `analise_pandas.py`: solução alternativa opcional usando pandas.

## Funcionalidades

- Leitura com `csv.DictReader`, sem pandas na solução principal.
- Validação de ID, cliente, data, tipo e valor.
- Tratamento de erros com `try/except`.
- Conversão de datas com `datetime.strptime`.
- Agrupamento mensal das transações.
- Cálculo de créditos, débitos, saldo, média, maior e menor valor.
- Identificação de operações acima de R$ 10.000,00.
- Exibição de relatório formatado.
- Exportação para JSON.
- Gráfico do saldo mensal com Matplotlib.
- Análise alternativa com Pandas.

## Base de testes

A base contém 23 linhas:

- 17 transações válidas;
- 6 transações inválidas;
- 4 meses diferentes;
- 3 transações acima do limite de R$ 10.000,00.

Os registros inválidos testam ID não numérico, cliente vazio, data fora do padrão, tipo não permitido, valor não numérico e valor negativo.

## Como executar no Google Colab

1. Abra o arquivo `analise_financeira.ipynb` no Google Colab.
2. Envie o arquivo `transacoes.csv` para a mesma sessão.
3. Selecione **Ambiente de execução > Executar tudo**.
4. Confira o relatório exibido e os arquivos `relatorio.json` e `grafico.png`.
5. Salve o notebook mantendo todas as saídas visíveis.

## Como executar localmente

É necessário Python 3.10 ou superior.

```bash
pip install pandas matplotlib jupyter
jupyter notebook analise_financeira.ipynb
```

Para executar a versão alternativa:

```bash
python analise_pandas.py
```

## Resultado esperado

Ao final da execução, o notebook informa o período analisado, o total de registros válidos e inválidos, as métricas de cada mês e as transações suspeitas. Também produz `relatorio.json` e `grafico.png`.

## Autoria

Eridá Lais
