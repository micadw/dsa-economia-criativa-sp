"""CNPJ por distrito e subprefeitura: estoque, MEI, aberturas e estoque ativo por ano.

Cruzamento feito no BigQuery: centróide do CEP (br_bd_diretorios_brasil.cep) dentro
do polígono do setor censitário 2022 (br_ibge_censo_2022.setor_censitario); os 9
primeiros dígitos do setor são o código IBGE do distrito. A saída é uma linha por
distrito com as séries compactadas em texto, para caber na tela do console.
"""
from __future__ import annotations

import re

import pandas as pd

ESTAB = "basedosdados.br_rf_cnpj.estabelecimentos"
SIMPLES = "basedosdados.br_rf_cnpj.simples"
CEP = "basedosdados.br_bd_diretorios_brasil.cep"
SETOR = "basedosdados.br_ibge_censo_2022.setor_censitario"
GRAUS = ["nucleo", "criativa", "ampliada"]
AREAS = ["Consumo", "Cultura", "Midias", "Tecnologia"]


def _case(tm: pd.DataFrame, col: str, outro: str) -> str:
    tm = tm[tm[col].notna() & (tm[col].astype(str) != "nan")]
    partes = " ".join(
        "WHEN c IN (" + ",".join(f"'{x}'" for x in g.cnae_subclasse_prefixo) + f") THEN '{k}'"
        for k, g in tm.groupby(col))
    return f"CASE {partes} ELSE '{outro}' END"


def sql_territorio(tabela_mestra: pd.DataFrame, data: str = "2026-05-01",
                   ano_ini: int = 2010, ano_fim: int = 2025, municipio: str = "3550308") -> str:
    tm = tabela_mestra.astype(str).replace({"núcleo": "nucleo", "Mídias": "Midias"})
    anos = f"GENERATE_ARRAY({ano_ini}, {ano_fim})"
    return f"""
WITH s AS (SELECT SUBSTR(id_setor_censitario,1,9) dist, geometria, pessoas FROM `{SETOR}` WHERE id_municipio='{municipio}'),
pop AS (SELECT dist, SUM(pessoas) pop FROM s GROUP BY 1),
c AS (SELECT cep, centroide FROM `{CEP}` WHERE id_municipio='{municipio}' AND centroide IS NOT NULL),
cd AS (SELECT c.cep, ANY_VALUE(s.dist) dist FROM c JOIN s ON ST_CONTAINS(s.geometria, c.centroide) GROUP BY 1),
e AS (SELECT cnpj_basico, cep, SUBSTR(cnae_fiscal_principal,1,5) c, situacao_cadastral sit, data_situacao_cadastral dsit, data_inicio_atividade dini
      FROM `{ESTAB}` WHERE data_referencia='{data}' AND sigla_uf='SP' AND id_municipio='{municipio}'),
j AS (SELECT IFNULL(cd.dist,'sem_distrito') dist, {_case(tm, 'grau', 'fora')} grau, {_case(tm, 'firjan_area', 'sem_area')} area,
             e.sit, e.dsit, e.dini, IFNULL(sm.opcao_mei=1 AND sm.data_exclusao_mei IS NULL, FALSE) mei
      FROM e LEFT JOIN cd USING (cep) LEFT JOIN `{SIMPLES}` sm USING (cnpj_basico)),
estoque AS (
  SELECT dist, g, COUNTIF(sit='2') ativos, COUNTIF(sit='2' AND mei) mei FROM (
    SELECT dist, grau g, sit, mei FROM j UNION ALL SELECT dist, area, sit, mei FROM j WHERE area!='sem_area'
    UNION ALL SELECT dist, 'total', sit, mei FROM j) GROUP BY 1,2),
serie AS (
  SELECT dist, g, a,
    COUNTIF(EXTRACT(YEAR FROM dini)=a) aberturas,
    COUNTIF(dini<=DATE(a,12,31) AND (sit='2' OR dsit>DATE(a,12,31))) ativos_fim_ano
  FROM (SELECT dist, grau g, sit, dsit, dini FROM j WHERE grau!='fora' UNION ALL SELECT dist, 'total', sit, dsit, dini FROM j),
       UNNEST({anos}) a
  GROUP BY 1,2,3),
est_s AS (SELECT dist, STRING_AGG(FORMAT('%s=%d/%d', g, ativos, mei), ' ' ORDER BY g) estoque FROM estoque GROUP BY 1),
ser_g AS (SELECT dist, g, STRING_AGG(CAST(aberturas AS STRING), ',' ORDER BY a) ab,
                 STRING_AGG(CAST(ativos_fim_ano AS STRING), ',' ORDER BY a) atv FROM serie GROUP BY 1,2),
ser_s AS (SELECT dist, STRING_AGG(FORMAT('%s:%s', g, ab), ' ' ORDER BY g) aberturas,
                 STRING_AGG(FORMAT('%s:%s', g, atv), ' ' ORDER BY g) ativos FROM ser_g GROUP BY 1)
SELECT dist, hab, estoque, aberturas, ativos FROM est_s LEFT JOIN ser_s USING (dist)
  LEFT JOIN (SELECT p.dist, p.pop AS hab FROM pop p) USING (dist)
ORDER BY 1
""".strip()


def ler_texto(caminho) -> list[dict]:
    """Lê o arquivo exportado: uma linha por distrito, `dist|hab|estoque|aberturas|ativos`.

    Obs.: no SELECT final, `pop` (nome da CTE) vira STRUCT; por isso a coluna sai como `hab`.
    """
    cols = ["dist", "hab", "estoque", "aberturas", "ativos"]
    linhas = []
    for ln in open(caminho, encoding="utf-8").read().splitlines():
        if ln.strip():
            linhas.append(dict(zip(cols, ln.split("|"))))
    return linhas


def parse_saida(linhas: list[dict], ano_ini: int = 2010, ano_fim: int = 2025):
    """Converte a saída compacta em três tabelas longas."""
    anos = list(range(ano_ini, ano_fim + 1))
    est, ser = [], []
    for r in linhas:
        for item in (r["estoque"] or "").split():
            g, v = item.split("=")
            a, m = v.split("/")
            est.append(dict(distrito=r["dist"], grupo=g, ativos=int(a), mei=int(m)))
        for campo in ("aberturas", "ativos"):
            for item in (r[campo] or "").split():
                g, vals = item.split(":")
                for ano, v in zip(anos, vals.split(",")):
                    ser.append(dict(distrito=r["dist"], grupo=g, ano=ano, medida=campo, valor=int(v)))
    pop = pd.DataFrame([dict(distrito=r["dist"], pop=int(r["hab"]) if r.get("hab") else None) for r in linhas])
    return pd.DataFrame(est), pd.DataFrame(ser), pop
