"""PIB municipal e CEMPRE (IBGE) e a estimativa do PIB cultural e criativo da capital.

O PIB dos Municípios só abre o valor adicionado em quatro setores. A participação do
setor cultural e criativo é estimada pela participação dele na massa de salários,
aplicada ao valor adicionado (VAB) e ao PIB. Usamos duas fontes de massa salarial
(RAIS e CEMPRE) e reportamos a faixa entre elas.
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import pandas as pd

API = "https://servicodados.ibge.gov.br/api/v3/agregados"


def _get(url: str):
    return json.load(urllib.request.urlopen(url.replace("[", "%5B").replace("]", "%5D"),
                                            timeout=300))


def baixar_pib(destino: Path, anos=range(2015, 2024), municipio="3550308") -> Path:
    url = (f"{API}/5938/periodos/{'|'.join(map(str, anos))}/variaveis/37|498|6575|517|525|543"
           f"?localidades=N6[{municipio}]")
    destino.write_text(json.dumps(_get(url)))
    return destino


def baixar_cempre(destino: Path, anos=(2022, 2023, 2024), municipio="3550308") -> Path:
    url = (f"{API}/9528/periodos/{'|'.join(map(str, anos))}/variaveis/706|707|708|662"
           f"?localidades=N6[{municipio}]&classificacao=12762[all]")
    destino.write_text(json.dumps(_get(url)))
    return destino


def ler_pib(caminho: Path) -> pd.DataFrame:
    linhas = []
    for v in json.loads(caminho.read_text()):
        for ano, val in v["resultados"][0]["series"][0]["serie"].items():
            linhas.append({"ano": int(ano), "variavel": v["id"], "mil_reais": pd.to_numeric(val, errors="coerce")})
    nomes = {"37": "pib", "498": "vab", "6575": "vab_servicos", "517": "vab_industria",
             "525": "vab_adm_publica", "543": "impostos"}
    df = pd.DataFrame(linhas).pivot(index="ano", columns="variavel", values="mil_reais")
    return df.rename(columns=nomes)


def ler_cempre(caminho: Path) -> pd.DataFrame:
    """Uma linha por categoria CNAE (seção, divisão, grupo ou classe) e ano."""
    linhas = []
    for v in json.loads(caminho.read_text()):
        for r in v["resultados"]:
            cat = list(r["classificacoes"][0]["categoria"].values())[0]
            for ano, val in r["series"][0]["serie"].items():
                linhas.append({"categoria": cat, "ano": int(ano), "variavel": v["id"], "valor": val})
    df = pd.DataFrame(linhas)
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")  # "-", "X" (sigilo) -> NaN
    nomes = {"706": "unidades_locais", "707": "pessoal_ocupado", "708": "assalariados",
             "662": "salarios_mil"}
    out = df.pivot_table(index=["categoria", "ano"], columns="variavel", values="valor",
                         aggfunc="first").rename(columns=nomes).reset_index()
    out["cnae_classe"] = out["categoria"].str.extract(r"^(\d{2}\.\d{2}-\d)")
    return out


def cempre_por_grupo(cempre: pd.DataFrame, tabela_mestra: pd.DataFrame) -> pd.DataFrame:
    """Soma o CEMPRE por grau e área Firjan; total da cidade pela categoria 'Total'."""
    cls = cempre.dropna(subset=["cnae_classe"]).merge(
        tabela_mestra[["cnae_classe", "grau", "firjan_area"]], on="cnae_classe", how="inner")
    cols = ["unidades_locais", "pessoal_ocupado", "assalariados", "salarios_mil"]
    por_grau = cls.groupby(["ano", "grau"])[cols].sum(min_count=1).reset_index()
    por_grau = por_grau.rename(columns={"grau": "grupo"}).assign(dim="grau")
    por_area = cls.dropna(subset=["firjan_area"]).groupby(["ano", "firjan_area"])[cols].sum(
        min_count=1).reset_index().rename(columns={"firjan_area": "grupo"}).assign(dim="area")
    total = cempre[cempre["categoria"] == "Total"][["ano"] + cols].assign(dim="total", grupo="Total")
    sigilo = cls.groupby("ano")["salarios_mil"].apply(lambda s: s.isna().sum()).rename("classes_sigilo")
    return pd.concat([por_grau, por_area, total]).merge(sigilo, on="ano", how="left")


def estimar_pib(pib: pd.Series, participacoes: pd.DataFrame) -> pd.DataFrame:
    """PIB estimado = participação na massa de rendimentos x PIB do ano.

    `participacoes`: colunas ano, recorte, fonte, pct. Hipótese: o setor tem a mesma
    razão entre salários e valor adicionado que a média da cidade. Tende a
    superestimar setores de salário alto e subestimar os de muito autônomo.
    """
    out = participacoes.merge(pib.rename("pib_mil").reset_index(), on="ano", how="left")
    out["pib_estimado_bi"] = out["pct"] / 100 * out["pib_mil"] / 1e6
    return out
