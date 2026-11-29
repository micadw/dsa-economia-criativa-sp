"""Consulta da RAIS na Base dos Dados (BigQuery), para rodar no Colab.

Exige um projeto do Google Cloud do usuário (billing_project_id). Conferir nomes
de colunas no dicionário da tabela antes da primeira rodada.
"""
from __future__ import annotations

import pandas as pd

TABELA = "basedosdados.br_me_rais.microdados_vinculos"


def sql_vinculos(prefixos_cnae: list[str], ano_ini: int = 2015, ano_fim: int = 2025,
                 municipio: str = "3550308") -> str:
    """Agrega vínculos ativos em 31/12 e remuneração por ano e classe CNAE."""
    filtro = " OR ".join(f"STARTS_WITH(cnae_2_subclasse, '{p}')" for p in prefixos_cnae)
    return f"""
    SELECT
      ano,
      SUBSTR(cnae_2_subclasse, 1, 5) AS cnae_classe,
      COUNT(*) AS vinculos,
      SUM(valor_remuneracao_dezembro) AS massa_dez,
      AVG(valor_remuneracao_media) AS rem_media
    FROM `{TABELA}`
    WHERE ano BETWEEN {ano_ini} AND {ano_fim}
      AND id_municipio = '{municipio}'
      AND sigla_uf = 'SP' AND vinculo_ativo_3112 = '1'
      AND ({filtro})
    GROUP BY 1, 2
    """


def sql_total_municipio(ano_ini: int = 2015, ano_fim: int = 2025,
                        municipio: str = "3550308") -> str:
    """Denominador: total de vínculos e massa do município."""
    return f"""
    SELECT ano, COUNT(*) AS vinculos, SUM(valor_remuneracao_dezembro) AS massa_dez
    FROM `{TABELA}`
    WHERE ano BETWEEN {ano_ini} AND {ano_fim}
      AND id_municipio = '{municipio}' AND sigla_uf = 'SP' AND vinculo_ativo_3112 = '1'
    GROUP BY 1
    """


def rodar(sql: str, billing_project_id: str) -> pd.DataFrame:
    import basedosdados as bd  # instalado no Colab: pip install basedosdados
    return bd.read_sql(sql, billing_project_id=billing_project_id)


def sql_agregado(tabela_mestra: pd.DataFrame, ano_ini: int = 2015, ano_fim: int = 2025,
                 municipio: str = "3550308") -> str:
    """Vínculos e massa de dezembro por ano × grau e por ano × área Firjan.

    Saída pequena (~100 linhas): roda no console do BigQuery (sandbox) ou no Colab.
    Usada no Sprint 2 (resultado em 03_ouro/rais_capital_agregado_2015_2025.csv).
    """
    def lst(s):
        return ",".join(f"'{c}'" for c in s)

    tm = tabela_mestra.astype(str)
    grau = "CASE " + " ".join(
        f"WHEN c IN ({lst(g.cnae_subclasse_prefixo)}) THEN '{k.replace('ú', 'u')}'"
        for k, g in tm.groupby("grau")) + " ELSE 'fora' END"
    tm_a = tm[tm.firjan_area.notna() & (tm.firjan_area != "nan")]
    area = "CASE " + " ".join(
        f"WHEN c IN ({lst(g.cnae_subclasse_prefixo)}) THEN '{k.replace('í', 'i')}'"
        for k, g in tm_a.groupby("firjan_area")) + " ELSE 'sem_area' END"
    base = (f"(SELECT ano, SUBSTR(cnae_2_subclasse,1,5) c, valor_remuneracao_dezembro r "
            f"FROM `{TABELA}` WHERE ano BETWEEN {ano_ini} AND {ano_fim} AND sigla_uf='SP' "
            f"AND id_municipio='{municipio}' AND vinculo_ativo_3112='1')")
    return (f"WITH v AS {base} SELECT ano, 'grau' AS dim, {grau} AS grupo, COUNT(*) AS vinculos, "
            f"ROUND(SUM(r)) AS massa_dez FROM v GROUP BY 1,2,3 UNION ALL SELECT ano, 'area', "
            f"{area}, COUNT(*), ROUND(SUM(r)) FROM v GROUP BY 1,2,3 ORDER BY 2,3,1")
