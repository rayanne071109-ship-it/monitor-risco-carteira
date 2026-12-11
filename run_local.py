"""Monitor de Risco — roda a análise e imprime a tabela por ativo.

Rodar:  python run_local.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "src"))

from risco import carregar_precos, resumo_risco

BASE = Path(__file__).parent
ARQUIVO = BASE / "data" / "raw" / "precos.csv"

precos = carregar_precos(ARQUIVO)
print(f"Preços lidos: {len(precos)} linhas, {precos['ativo'].nunique()} ativos")

resumo = resumo_risco(precos)

# Mostra em porcentagem, para ler fácil
tabela = resumo.copy()
tabela["retorno_medio"] = (tabela["retorno_medio"] * 100).round(2)
tabela["volatilidade"] = (tabela["volatilidade"] * 100).round(2)

print("\nRisco por ativo (retorno médio e volatilidade em % ao dia):")
print(tabela.to_string(index=False))
