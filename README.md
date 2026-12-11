# Monitor de Risco e Otimização de Carteira Multi-Ativos

Pipeline de dados e análise de risco para otimização de carteiras de investimentos.

**Status: em construção** — projeto de portfólio, em desenvolvimento.

## O que este projeto faz

Ele lê preços de ativos, calcula o retorno diário de cada um e resume o risco por ativo:

- **retorno diário:** quanto o preço subiu ou caiu em relação ao dia anterior
- **retorno médio:** a média dos retornos diários
- **volatilidade:** o desvio padrão dos retornos diários — quanto maior, mais o preço oscila, maior o risco
- **alerta de risco:** marca como `ALTO` o ativo com volatilidade acima de 2% ao dia, e como `OK` os demais

Isso não é recomendação de investimento. É um estudo de como medir risco com dados, para ajudar a decidir com mais informação.

## Como funciona

```
precos.csv (data, ativo, preco)
      |
      v
retorno diário = preco de hoje / preco de ontem - 1
      |
      v
por ativo: retorno médio, volatilidade (desvio padrão), alerta
```

## Tecnologias

- Python, SQL, pandas

## Estrutura

```
monitor-risco-carteira/
├── README.md
├── data/
│   └── raw/
│       └── precos.csv              # dados de exemplo: 3 ativos, 10 dias
├── src/
│   └── risco.py                    # cálculo de retorno, volatilidade e alerta
├── sql/
│   └── risco.sql                   # mesma agregação, em SQL
├── run_local.py                    # roda a análise e imprime a tabela
└── requirements.txt
```

## Como rodar

```bash
pip install -r requirements.txt
python run_local.py
```

Ele lê `data/raw/precos.csv` e imprime uma tabela por ativo, com retorno médio, volatilidade e alerta.

## Dados de exemplo

`data/raw/precos.csv` — preços de 3 ativos, 10 dias cada:

| coluna | o que é |
|---|---|
| `data` | data da cotação |
| `ativo` | PETR4, VALE3 ou ITUB4 |
| `preco` | preço de fechamento do dia |

Os preços são dados de exemplo, criados só para testar o cálculo. Não são cotações reais.

## Próximos passos

- Testar outros limiares de alerta de risco.
- Adicionar mais ativos e um período maior.
- Exibir o resumo em um dashboard.

## Autora

Rayanne da Silva Rosa Fernandes — Engenheira de Dados Júnior
LinkedIn: linkedin.com/in/rayannerosacloud — GitHub: github.com/rayanne071109-ship-it
