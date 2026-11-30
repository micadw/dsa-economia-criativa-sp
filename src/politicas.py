"""Inventário de políticas culturais e correlatas por distrito (Sprint 8).

Só fontes públicas:
- SMC: cadastro dos equipamentos municipais de cultura (dados abertos, base 2025);
- GeoSampa (WFS): equipamentos de outras esferas, CEUs (SME), Fab Labs e telecentros
  (SMIT), unidades Adesampa/Teia (SMDET), atrativos turísticos (SMTUR), bens tombados
  e áreas da Lei de Fomento à Cultura da Periferia (Lei 16.496/2016).

Nenhum dado pessoal: a camada de responsáveis legais do Fomento à Periferia não é usada,
e telefones/e-mails são descartados.
"""
from __future__ import annotations

import unicodedata

import geopandas as gpd
import pandas as pd

from .config import pasta_dados
from . import editais
from .territorio_ouro import distritos

WFS = "https://wfs.geosampa.prefeitura.sp.gov.br/geoserver/ows"
CAMADAS = [
    "fomento_cultura_periferia", "equipamento_cultura_bibliotecas",
    "equipamento_cultura_espacos_culturais", "equipamento_cultura_teatro_cinema_show",
    "equipamento_cultura_museus", "equipamento_cultura_outros", "equipamento_educacao_ceu",
    "conectividade_fablab_grande", "conectividade_fablab_pequeno", "conectividade_telecentro",
    "adesampa", "turismo", "patrimonio_cultural_bem_tombado",
]
SMC_2025 = "base-de-dados-dos-equipamentos-municipais_2025_formato-aberto.csv"

# agrupamento dos tipos do cadastro da SMC
TIPO_SMC = {
    "Biblioteca": "Biblioteca", "Ponto de leitura": "Ponto/Bosque de leitura",
    "Bosque de leitura": "Ponto/Bosque de leitura", "Hemeroteca": "Biblioteca",
    "Gibiteca": "Biblioteca", "Sala de cinema": "Sala de cinema (Circuito Spcine)",
    "Museu/Acervo": "Museu/Acervo", "Teatro": "Teatro",
    "Casa de Cultura Municipal": "Casa de Cultura", "Centro Cultural": "Centro Cultural",
    "Escola": "Escola de arte", "Estúdio Criativo": "Estúdio Criativo",
    "Auditório": "Outro", "Administrativo": "Outro",
}


def _norm(s) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return " ".join(s.lower().replace("'", " ").replace("-", " ").split())


def baixar_geosampa(destino=None) -> None:
    """Baixa as camadas do GeoSampa em GeoJSON (EPSG:4326)."""
    import requests
    destino = destino or pasta_dados() / "01_bronze" / "politicas" / "geosampa"
    destino.mkdir(parents=True, exist_ok=True)
    for c in CAMADAS:
        r = requests.get(WFS, params=dict(service="WFS", version="2.0.0", request="GetFeature",
                                          typeNames=f"geoportal:{c}", srsName="EPSG:4326",
                                          outputFormat="application/json"), timeout=300)
        r.raise_for_status()
        (destino / f"{c}.geojson").write_bytes(r.content)


def _ler(c: str) -> gpd.GeoDataFrame:
    return gpd.read_file(pasta_dados() / "01_bronze" / "politicas" / "geosampa" / f"{c}.geojson")


def _no_distrito(g: gpd.GeoDataFrame, dist: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    g = g.to_crs(31983).copy()
    g["geometry"] = g.geometry.representative_point()
    j = gpd.sjoin(g, dist.to_crs(31983)[["distrito", "geometry"]], how="left", predicate="within")
    return j.drop(columns=["index_right"])


def smc_equipamentos(dist: gpd.GeoDataFrame) -> pd.DataFrame:
    p = pasta_dados() / "01_bronze" / "politicas" / "equip_smc" / SMC_2025
    d = pd.read_csv(p, sep=";", encoding="latin1")
    d.columns = [" ".join(c.split()) for c in d.columns]
    d = d.rename(columns={"tipo de equipamento": "tipo_orig", "nome do equipamento (espaço cultural)": "nome",
                          "status de funcionamento": "status", "ano de inauguração": "ano_inauguracao",
                          "distrito": "nome_distrito"})
    chave = dist[["distrito", "nome"]].assign(k=lambda x: x["nome"].map(_norm))
    d["k"] = d["nome_distrito"].map(_norm)
    d = d.merge(chave[["distrito", "k"]], on="k", how="left")
    d["tipo_orig"] = d["tipo_orig"].str.strip()
    d["tipo"] = d["tipo_orig"].map(TIPO_SMC).fillna("Outro")
    d["ano_inauguracao"] = pd.to_numeric(d["ano_inauguracao"], errors="coerce").astype("Int64")
    return d.assign(fonte="SMC – cadastro de equipamentos 2025", secretaria="SMC",
                    politica="Equipamento cultural municipal", esfera="Municipal")[
        ["fonte", "secretaria", "politica", "tipo", "esfera", "nome", "status",
         "ano_inauguracao", "distrito"]]


def geosampa_itens(dist: gpd.GeoDataFrame) -> pd.DataFrame:
    partes = []
    # equipamentos culturais de outras esferas (os municipais vêm do cadastro da SMC)
    for c, tipo in [("equipamento_cultura_bibliotecas", "Biblioteca"),
                    ("equipamento_cultura_espacos_culturais", "Centro Cultural"),
                    ("equipamento_cultura_teatro_cinema_show", None),
                    ("equipamento_cultura_museus", "Museu/Acervo"),
                    ("equipamento_cultura_outros", "Outro")]:
        g = _no_distrito(_ler(c), dist)
        g = g[g["nm_esfera_administrativa_equipamento"] != "Municipal"]
        t = tipo or g["nm_tipo_equipamento"].str.strip().map(
            {"Salas de Cinema": "Sala de cinema", "Salas de Teatro": "Teatro"})
        partes.append(pd.DataFrame(dict(
            fonte="GeoSampa", secretaria="Outras esferas", politica="Equipamento cultural não municipal",
            tipo=t, esfera=g["nm_esfera_administrativa_equipamento"], nome=g["nm_equipamento"],
            distrito=g["distrito"])))
    # CEUs: a camada traz cada escola do CEU; agrupo pelo complexo (endereço/coordenada)
    c = _ler("equipamento_educacao_ceu").to_crs(31983)
    blocos = gpd.GeoDataFrame(geometry=list(c.buffer(300).union_all().geoms), crs=31983)
    blocos["nome"] = [", ".join(sorted(set(c[c.within(b)]["nm_bairro_equipamento"].dropna())))[:60]
                      for b in blocos.geometry]
    g = _no_distrito(blocos.to_crs(4326), dist)
    partes.append(pd.DataFrame(dict(fonte="GeoSampa", secretaria="SME", politica="CEU", tipo="CEU",
                                    esfera="Municipal", nome="CEU (" + g["nome"] + ")", distrito=g["distrito"])))
    for c, tipo in [("conectividade_fablab_grande", "Fab Lab"), ("conectividade_fablab_pequeno", "Fab Lab"),
                    ("conectividade_telecentro", "Telecentro")]:
        g = _no_distrito(_ler(c), dist)
        partes.append(pd.DataFrame(dict(fonte="GeoSampa", secretaria="SMIT", politica=tipo, tipo=tipo,
                                        esfera="Municipal", nome=g["nm_telecentro_fablab"], distrito=g["distrito"])))
    g = _no_distrito(_ler("adesampa"), dist)
    partes.append(pd.DataFrame(dict(fonte="GeoSampa", secretaria="SMDET/Adesampa",
                                    politica=g["nm_programa"].map({"Teia": "Teia (coworking público)",
                                                                   "Atendimento": "Atendimento ao empreendedor"}),
                                    tipo=g["nm_programa"], esfera="Municipal", nome=g["nm_unidade"],
                                    distrito=g["distrito"])))
    g = _no_distrito(_ler("turismo"), dist)
    partes.append(pd.DataFrame(dict(fonte="GeoSampa", secretaria="SMTUR", politica="Atrativo turístico",
                                    tipo=g["nm_categoria_ponto_turistico"], esfera="—",
                                    nome=g["nm_atrativo_turistico"], distrito=g["distrito"])))
    return pd.concat(partes, ignore_index=True)


def tombados(dist: gpd.GeoDataFrame) -> pd.DataFrame:
    g = _no_distrito(_ler("patrimonio_cultural_bem_tombado"), dist)
    return g.groupby("distrito").size().rename("bens_tombados_lotes").reset_index()


def areas_fomento_periferia(dist: gpd.GeoDataFrame) -> pd.DataFrame:
    g = _ler("fomento_cultura_periferia")
    g["k"] = g["nm_distrito_municipal"].map(_norm)
    m = dist[["distrito", "nome"]].assign(k=lambda x: x["nome"].map(_norm))
    out = m.merge(g[["k", "cd_categoria_fomento_cultura_periferia"]], on="k", how="left")
    return out.rename(columns={"cd_categoria_fomento_cultura_periferia": "area_fomento_periferia"})[
        ["distrito", "area_fomento_periferia"]]


def montar() -> dict[str, pd.DataFrame]:
    dist = distritos()
    smc = smc_equipamentos(dist)
    geo = geosampa_itens(dist)
    inv = pd.concat([smc, geo], ignore_index=True)
    inv = inv.merge(dist.drop(columns="geometry").rename(columns={"nome": "nome_distrito"}),
                    on="distrito", how="left")

    ativos = inv[inv["status"].isna() | (inv["status"] == "Em funcionamento")]
    w = (ativos.assign(col=lambda x: x["politica"] + " | " + x["tipo"].fillna(""))
         .pivot_table(index="distrito", columns="col", values="nome", aggfunc="count", fill_value=0))
    resumo = pd.DataFrame(index=w.index)
    smc_cols = [c for c in w.columns if c.startswith("Equipamento cultural municipal")]
    for c in smc_cols:
        resumo["smc_" + _norm(c.split(" | ")[1]).replace(" ", "_").replace("/", "_")] = w[c]
    resumo["smc_total"] = w[smc_cols].sum(axis=1)
    resumo["outras_esferas_cultura"] = w[[c for c in w.columns if c.startswith("Equipamento cultural não")]].sum(axis=1)
    for pref, nome in [("CEU", "ceu"), ("Fab Lab", "fab_lab"), ("Telecentro", "telecentro"),
                       ("Teia", "teia"), ("Atendimento ao empreendedor", "adesampa_atendimento"),
                       ("Atrativo turístico", "atrativos_turisticos")]:
        cs = [c for c in w.columns if c.startswith(pref)]
        resumo[nome] = w[cs].sum(axis=1) if cs else 0
    base = dist.drop(columns="geometry")[["distrito", "nome", "subprefeitura", "regiao"]]
    resumo = (base.merge(resumo.reset_index(), on="distrito", how="left")
              .merge(tombados(dist), on="distrito", how="left")
              .merge(areas_fomento_periferia(dist), on="distrito", how="left"))
    fcp = editais.montar()["total"].dropna(subset=["distrito"])
    resumo = resumo.merge(fcp, on="distrito", how="left")
    num = resumo.columns.difference(["distrito", "nome", "subprefeitura", "regiao", "area_fomento_periferia"])
    inteiros = [c for c in num if not c.startswith("fcp_")]
    resumo[inteiros] = resumo[inteiros].fillna(0).astype(int)
    resumo["fcp_projetos_2016_2023"] = resumo["fcp_projetos_2016_2023"].fillna(0).round(2)
    resumo["fcp_valor_2016_2023"] = resumo["fcp_valor_2016_2023"].fillna(0).round(2)

    # chegada de equipamentos da SMC por distrito e ano (para o antes/depois do Sprint 9)
    chegadas = (smc.dropna(subset=["ano_inauguracao", "distrito"])
                .query("ano_inauguracao >= 2000")
                .groupby(["distrito", "ano_inauguracao", "tipo"]).size().rename("n").reset_index())

    o = pasta_dados() / "03_ouro"
    inv.to_csv(o / "politicas_inventario_itens.csv", index=False)
    resumo.to_csv(o / "politicas_distrito.csv", index=False)
    chegadas.to_csv(o / "politicas_smc_chegadas_2000_2025.csv", index=False)
    return dict(itens=inv, distrito=resumo, chegadas=chegadas)
