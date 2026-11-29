"""Camada ouro territorial: CNPJ por distrito e subprefeitura (Sprint 6).

Entrada: texto exportado da consulta `territorio.sql_territorio` (BigQuery),
malha de distritos do IBGE (Censo 2022) e `ref/distrito_subprefeitura.csv`.
Saída: CSVs ouro (estoque 2026 e séries 2010-2025) e GeoJSON simplificado.
"""
from __future__ import annotations

import unicodedata

import geopandas as gpd
import numpy as np
import pandas as pd

from .config import RAIZ, pasta_dados
from .territorio import ler_texto, parse_saida

GRUPOS = ["nucleo", "criativa", "ampliada", "total"]
AREAS = ["Consumo", "Cultura", "Midias", "Tecnologia"]
LIMIAR = 5          # células 1..4 suprimidas nas saídas públicas
DATA_CNPJ = "202605"


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return " ".join(s.lower().replace("'", " ").replace("-", " ").split())


def distritos() -> gpd.GeoDataFrame:
    """Malha IBGE + subprefeitura/região (SMUL)."""
    g = gpd.read_file(pasta_dados() / "01_bronze" / "geo" / "SP_distritos_CD2022.gpkg")
    g = g[["CD_DIST", "NM_DIST", "geometry"]].rename(
        columns={"CD_DIST": "distrito", "NM_DIST": "nome"})
    g["distrito"] = g["distrito"].astype(str)
    g = g[g["distrito"].str.startswith("3550308")].dissolve(by=["distrito", "nome"], as_index=False)
    m = pd.read_csv(RAIZ / "ref" / "distrito_subprefeitura.csv", sep=";")
    m["k"] = m["distrito"].map(_norm)
    g["k"] = g["nome"].map(_norm)
    g = g.merge(m[["k", "subprefeitura", "regiao"]], on="k", how="left").drop(columns="k")
    faltam = g[g["subprefeitura"].isna()]["nome"].tolist()
    if faltam:
        raise ValueError(f"Distritos sem subprefeitura: {faltam}")
    return g


def _suprimir(s: pd.Series) -> pd.Series:
    return s.where(~s.between(1, LIMIAR - 1), np.nan)


def montar(caminho_txt=None):
    d = pasta_dados()
    caminho_txt = caminho_txt or d / "01_bronze" / f"cnpj_territorio_{DATA_CNPJ}.txt"
    est, ser, pop = parse_saida(ler_texto(caminho_txt))
    geo = distritos()
    meta = geo.drop(columns="geometry")

    # ---- estoque (largo) por distrito --------------------------------------
    w = est.pivot_table(index="distrito", columns="grupo", values=["ativos", "mei"],
                        aggfunc="sum", fill_value=0)
    w.columns = [f"{m}_{g}" for m, g in w.columns]
    w = w.reset_index().merge(pop, on="distrito", how="left")
    sem = w[w["distrito"] == "sem_distrito"].copy()
    w = meta.merge(w, on="distrito", how="left")
    cont = [c for c in w.columns if c.startswith(("ativos_", "mei_"))]
    w[cont] = w[cont].fillna(0).astype(int)

    def indicadores(t: pd.DataFrame) -> pd.DataFrame:
        t = t.copy()
        for g in GRUPOS[:3]:
            t[f"por_mil_hab_{g}"] = (t[f"ativos_{g}"] / t["pop"] * 1000).round(2)
            t[f"pct_total_{g}"] = (t[f"ativos_{g}"] / t["ativos_total"] * 100).round(2)
            t[f"pct_mei_{g}"] = (t[f"mei_{g}"] / t[f"ativos_{g}"] * 100).round(1)
        t["pct_criativo_total"] = ((t[["ativos_nucleo", "ativos_criativa", "ativos_ampliada"]]
                                    .sum(axis=1)) / t["ativos_total"] * 100).round(2)
        # quociente locacional do núcleo (vs. município, só distritos georreferenciados)
        base = t["ativos_nucleo"].sum() / t["ativos_total"].sum()
        t["ql_nucleo"] = ((t["ativos_nucleo"] / t["ativos_total"]) / base).round(3)
        return t

    dist = indicadores(w)
    sub = indicadores(
        w.groupby(["regiao", "subprefeitura"], as_index=False)[cont + ["pop"]].sum())

    # ---- séries 2010-2025 -------------------------------------------------
    ser = ser.merge(meta, on="distrito", how="left")
    ser.loc[ser["distrito"] == "sem_distrito", ["nome", "subprefeitura", "regiao"]] = \
        "Sem distrito (CEP não georreferenciado)"
    ser_sub = (ser[ser["distrito"] != "sem_distrito"]
               .groupby(["regiao", "subprefeitura", "grupo", "ano", "medida"],
                        as_index=False)["valor"].sum())
    ser_mun = ser.groupby(["grupo", "ano", "medida"], as_index=False)["valor"].sum()

    # ---- cobertura --------------------------------------------------------
    cob = pd.DataFrame({
        "grupo": GRUPOS,
        "ativos_georref": [dist[f"ativos_{g}"].sum() for g in GRUPOS],
        "ativos_sem_distrito": [int(sem[f"ativos_{g}"].iloc[0]) if len(sem) else 0
                                for g in GRUPOS],
    })
    cob["pct_georref"] = (cob["ativos_georref"] /
                          (cob["ativos_georref"] + cob["ativos_sem_distrito"]) * 100).round(1)

    # ---- versões públicas (supressão) --------------------------------------
    def publico(t: pd.DataFrame, cols) -> pd.DataFrame:
        t = t.copy()
        for c in cols:
            t[c] = _suprimir(t[c])
        return t

    o = d / "03_ouro"
    cont_d = [c for c in dist.columns if c.startswith(("ativos_", "mei_"))]
    publico(dist, cont_d).to_csv(o / f"cnpj_distrito_{DATA_CNPJ}.csv", index=False)
    publico(sub, cont_d).to_csv(o / f"cnpj_subprefeitura_{DATA_CNPJ}.csv", index=False)
    publico(ser, ["valor"]).to_csv(o / "cnpj_serie_distrito_2010_2025.csv", index=False)
    publico(ser_sub, ["valor"]).to_csv(o / "cnpj_serie_subprefeitura_2010_2025.csv", index=False)
    ser_mun.to_csv(o / "cnpj_serie_municipio_2010_2025.csv", index=False)
    cob.to_csv(o / f"cnpj_cobertura_territorial_{DATA_CNPJ}.csv", index=False)

    # ---- geometrias simplificadas (painel) ---------------------------------
    g = geo.to_crs(31983)
    g["geometry"] = g.simplify(25)
    gs = g.dissolve(by=["regiao", "subprefeitura"], as_index=False)[
        ["regiao", "subprefeitura", "geometry"]]
    g.to_crs(4326).to_file(o / "distritos_sp.geojson", driver="GeoJSON",
                           COORDINATE_PRECISION=5)
    gs.to_crs(4326).to_file(o / "subprefeituras_sp.geojson", driver="GeoJSON",
                            COORDINATE_PRECISION=5)
    return dict(distrito=dist, subprefeitura=sub, serie=ser, serie_sub=ser_sub,
                serie_mun=ser_mun, cobertura=cob)
