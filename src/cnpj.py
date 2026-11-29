"""Empresas e MEI ativos na capital pelo CNPJ (Receita Federal, via Base dos Dados).

Roda no console do BigQuery (sandbox) ou no Colab com `rais.rodar`.
"""
from __future__ import annotations

import pandas as pd

ESTAB = "basedosdados.br_rf_cnpj.estabelecimentos"   # endereço novo (2026); br_me_cnpj foi descontinuado
SIMPLES = "basedosdados.br_rf_cnpj.simples"


def _case(tm: pd.DataFrame, col: str, outro: str) -> str:
    tm = tm[tm[col].notna() & (tm[col].astype(str) != "nan")]
    partes = " ".join(
        "WHEN c IN (" + ",".join(f"'{x}'" for x in g.cnae_subclasse_prefixo) + f") THEN '{k}'"
        for k, g in tm.groupby(col))
    return f"CASE {partes} ELSE '{outro}' END"


def sql_mei(tabela_mestra: pd.DataFrame, datas=("2022-08-01", "2026-05-01"),
            municipio: str = "3550308") -> str:
    """Estabelecimentos ativos e MEI ativos por retrato mensal, grau, área Firjan e seção CNAE.

    MEI ativo na data: opcao_mei = 1, data_opcao_mei <= data e sem exclusão até a data.
    O nível gratuito da Base dos Dados mostra retratos até 2026-05 (nov/2026).
    """
    tm = tabela_mestra.astype(str).replace({"núcleo": "nucleo", "Mídias": "Midias"})
    lista = ",".join(f"'{d}'" for d in datas)
    base = (
        f"WITH e AS (SELECT data_referencia d, cnpj_basico, SUBSTR(cnae_fiscal_principal,1,5) c, "
        f"SUBSTR(cnae_fiscal_principal,1,2) dv FROM `{ESTAB}` WHERE data_referencia IN ({lista}) "
        f"AND sigla_uf='SP' AND id_municipio='{municipio}' AND situacao_cadastral='2'), "
        f"j AS (SELECT e.*, IFNULL(s.opcao_mei=1 AND s.data_opcao_mei<=e.d AND "
        f"(s.data_exclusao_mei IS NULL OR s.data_exclusao_mei>e.d), FALSE) mei "
        f"FROM e LEFT JOIN `{SIMPLES}` s USING (cnpj_basico)) "
    )
    sec = ("CASE WHEN dv IN ('90','91','92','93') THEN 'R_artes_cultura_esporte' "
           "WHEN dv BETWEEN '58' AND '63' THEN 'J_informacao_comunicacao' ELSE 'outras' END")
    return (base
            + f"SELECT d, 'grau' dim, {_case(tm, 'grau', 'fora')} grupo, COUNT(*) estab, COUNTIF(mei) mei FROM j GROUP BY 1,2,3 "
            + f"UNION ALL SELECT d, 'area', {_case(tm, 'firjan_area', 'sem_area')}, COUNT(*), COUNTIF(mei) FROM j GROUP BY 1,2,3 "
            + f"UNION ALL SELECT d, 'secao', {sec}, COUNT(*), COUNTIF(mei) FROM j GROUP BY 1,2,3 ORDER BY 2,3,1")
