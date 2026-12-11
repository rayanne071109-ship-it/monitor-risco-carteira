"""Monitor de Risco — cálculo de retorno, volatilidade e alerta.

Usa só pandas. Não precisa de banco nem de internet.

Regras:
- retorno diário = preço de hoje / preço de ontem - 1
- retorno médio = média dos retornos diários do ativo
- volatilidade = desvio padrão dos retornos diários do ativo
- alerta = ALTO se a volatilidade for maior que 2% ao dia, senão OK
"""
import pandas as pd

LIMITE_VOLATILIDADE = 0.02  # 2% ao dia


def carregar_precos(caminho):
    """Lê o CSV de preços e ordena por ativo e data."""
    df = pd.read_csv(caminho, parse_dates=["data"])
    return df.sort_values(["ativo", "data"])


def calcular_retornos(df):
    """Adiciona a coluna retorno_diario, por ativo."""
    df = df.copy()
    df["retorno_diario"] = df.groupby("ativo")["preco"].pct_change()
    return df


def resumo_risco(df):
    """Resume por ativo: retorno médio, volatilidade e alerta."""
    df_retornos = calcular_retornos(df).dropna(subset=["retorno_diario"])
    resumo = (
        df_retornos.groupby("ativo")["retorno_diario"]
        .agg(retorno_medio="mean", volatilidade="std", qtd_dias="size")
        .reset_index()
    )
    resumo["alerta"] = resumo["volatilidade"].apply(
        lambda v: "ALTO" if v > LIMITE_VOLATILIDADE else "OK"
    )
    return resumo.sort_values("volatilidade", ascending=False)
