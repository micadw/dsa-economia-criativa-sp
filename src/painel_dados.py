"""Prepara os agregados públicos (camada ouro) para o painel em `painel/dados/`.

Só entram tabelas agregadas e já com supressão de células pequenas.
Uso: python -m src.painel_dados
"""
from __future__ import annotations

import shutil

import pandas as pd

from .config import RAIZ, pasta_dados

DESTINO = RAIZ / "painel" / "dados"

COPIAS = {
    "pnad_indicadores_cultura_2016_2025.csv": "pnad_indicadores.csv",
    "pnad_cultura_vs_total_2022_2025.csv": "pnad_cultura_vs_total.csv",
    "pnad_participacao_renda_trabalho_2022_2025.csv": "pnad_renda_trabalho.csv",
    "rais_capital_indicadores_2015_2025_v1.csv": "rais_indicadores.csv",
    "pib_cultural_criativo_estimado_2022_2023_v1.csv": "pib_estimado.csv",
    "cempre_capital_grupos_2022_2024_v1.csv": "cempre_grupos.csv",
    "censo2022_sp_informalidade_secoes.csv": "censo_informalidade.csv",
    "pib_capital_2015_2023.csv": "pib_municipal.csv",
    "cnpj_distrito_202605.csv": "cnpj_distrito.csv",
    "cnpj_subprefeitura_202605.csv": "cnpj_subprefeitura.csv",
    "cnpj_serie_subprefeitura_2010_2025.csv": "cnpj_serie_subprefeitura.csv",
    "cnpj_serie_municipio_2010_2025.csv": "cnpj_serie_municipio.csv",
    "cnpj_cobertura_territorial_202605.csv": "cnpj_cobertura.csv",
    "distritos_sp.geojson": "distritos.geojson",
    "subprefeituras_sp.geojson": "subprefeituras.geojson",
    "politicas_distrito.csv": "politicas_distrito.csv",
    "politicas_smc_chegadas_2000_2025.csv": "politicas_smc_chegadas.csv",
    "editais_fcp_distrito_ano_2016_2023.csv": "editais_fcp_distrito_ano.csv",
    "editais_fcp_edicoes.csv": "editais_fcp_edicoes.csv",
    "editais_fcp_10a_area_macroregiao.csv": "editais_fcp_10a.csv",
    "antes_depois_resultados.csv": "antes_depois_resultados.csv",
    "antes_depois_event_study.csv": "antes_depois_event_study.csv",
}

NOMES_GRUPO = {"nucleo": "Núcleo", "núcleo": "Núcleo", "criativa": "Criativa",
               "ampliada": "Ampliada", "fora": "Fora do recorte", "total": "Total",
               "sem_area": "Sem área", "Midias": "Mídias"}


def preparar() -> list[str]:
    o = pasta_dados() / "03_ouro"
    DESTINO.mkdir(parents=True, exist_ok=True)
    for src, dst in COPIAS.items():
        shutil.copy(o / src, DESTINO / dst)

    # RAIS e MEI vêm com ';' — padroniza para ','
    r = pd.read_csv(o / "rais_capital_agregado_2015_2025_v1.csv", sep=";")
    r["grupo"] = r["grupo"].replace(NOMES_GRUPO)
    r["massa_dez_mi"] = (r.pop("massa_dez") / 1e6).round(2)
    r.to_csv(DESTINO / "rais_agregado.csv", index=False)

    m = pd.read_csv(o / "cnpj_mei_capital_202605_v1.csv", sep=";")
    m["grupo"] = m["grupo"].replace(NOMES_GRUPO)
    m.drop(columns="d").to_csv(DESTINO / "cnpj_mei_municipio.csv", index=False)

    # série por distrito: só núcleo/criativa/ampliada/total, sem colunas repetidas
    s = pd.read_csv(o / "cnpj_serie_distrito_2010_2025.csv", dtype={"distrito": str})
    s[["distrito", "grupo", "ano", "medida", "valor"]].to_csv(
        DESTINO / "cnpj_serie_distrito.csv", index=False)
    # inventário de itens: sem status interno nem colunas redundantes
    i = pd.read_csv(o / "politicas_inventario_itens.csv", dtype={"distrito": str})
    i[["secretaria", "politica", "tipo", "esfera", "nome", "status", "ano_inauguracao",
       "distrito", "nome_distrito", "subprefeitura", "regiao"]].to_csv(
        DESTINO / "politicas_inventario.csv", index=False)
    return sorted(p.name for p in DESTINO.iterdir())


if __name__ == "__main__":
    print(preparar())
