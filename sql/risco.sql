-- Monitor de Risco: retorno médio, volatilidade e alerta, por ativo
-- Mesma agregação do src/risco.py, em SQL.
-- A tabela precos precisa ter: data (DATE), ativo (TEXT) e preco (NUMERIC).
-- retorno diário = preco de hoje / preco de ontem - 1
-- volatilidade = desvio padrão dos retornos diários
-- alerta = ALTO se a volatilidade for maior que 0,02 (2% ao dia), senão OK

WITH retornos AS (
  SELECT
    data,
    ativo,
    preco,
    preco / LAG(preco) OVER (PARTITION BY ativo ORDER BY data) - 1 AS retorno_diario
  FROM precos
)
SELECT
  ativo,
  AVG(retorno_diario) AS retorno_medio,
  STDDEV(retorno_diario) AS volatilidade,
  COUNT(*) AS qtd_dias,
  CASE WHEN STDDEV(retorno_diario) > 0.02 THEN 'ALTO' ELSE 'OK' END AS alerta
FROM retornos
WHERE retorno_diario IS NOT NULL
GROUP BY ativo
ORDER BY volatilidade DESC;
