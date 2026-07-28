"""Versão opcional da análise financeira usando pandas.

Execute com:
    python analise_pandas.py
"""

from pathlib import Path

import pandas as pd


ARQUIVO_CSV = Path(__file__).with_name("transacoes.csv")
LIMITE_SUSPEITO = 10000.00


def carregar_e_limpar_dados(caminho=ARQUIVO_CSV):
    """Carrega o CSV e aplica as mesmas regras da solução nativa."""
    df = pd.read_csv(caminho, dtype=str)
    total_lido = len(df)

    df["id_numerico"] = pd.to_numeric(df["id"], errors="coerce")
    df["data_convertida"] = pd.to_datetime(
        df["data"], format="%Y-%m-%d", errors="coerce"
    )
    df["valor_numerico"] = pd.to_numeric(df["valor"], errors="coerce")
    cliente_valido = df["cliente_id"].fillna("").str.strip().ne("")
    tipo_valido = df["tipo"].isin(["credito", "debito"])

    mascara_valida = (
        df["id_numerico"].notna()
        & cliente_valido
        & df["data_convertida"].notna()
        & tipo_valido
        & df["valor_numerico"].gt(0)
    )

    dados = df.loc[mascara_valida].copy()
    dados = dados.drop_duplicates(subset="id", keep="first")
    dados["mes"] = dados["data_convertida"].dt.strftime("%Y-%m")
    invalidas = total_lido - len(dados)
    return dados, total_lido, invalidas


def gerar_resumo_pandas(dados):
    """Agrupa as transações por mês e calcula as métricas solicitadas."""
    resumo = (
        dados.groupby("mes")
        .agg(
            quantidade=("id", "count"),
            valor_medio=("valor_numerico", "mean"),
            maior_valor=("valor_numerico", "max"),
            menor_valor=("valor_numerico", "min"),
        )
        .sort_index()
    )

    creditos = (
        dados[dados["tipo"] == "credito"]
        .groupby("mes")["valor_numerico"]
        .sum()
        .rename("total_credito")
    )
    debitos = (
        dados[dados["tipo"] == "debito"]
        .groupby("mes")["valor_numerico"]
        .sum()
        .rename("total_debito")
    )

    resumo = resumo.join([creditos, debitos]).fillna(0)
    resumo["saldo"] = resumo["total_credito"] - resumo["total_debito"]
    return resumo[
        [
            "quantidade",
            "total_credito",
            "total_debito",
            "saldo",
            "valor_medio",
            "maior_valor",
            "menor_valor",
        ]
    ]


def main():
    dados, total_lido, invalidas = carregar_e_limpar_dados()
    resumo = gerar_resumo_pandas(dados)
    suspeitas = dados[dados["valor_numerico"] > LIMITE_SUSPEITO]

    print("===== ANÁLISE ALTERNATIVA COM PANDAS =====")
    print(f"Total de linhas lidas: {total_lido}")
    print(f"Linhas válidas: {len(dados)}")
    print(f"Linhas inválidas: {invalidas}\n")
    print(resumo.round(2).to_string())
    print(f"\nTransações suspeitas: {len(suspeitas)}")


if __name__ == "__main__":
    main()
