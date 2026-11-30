"""Editais de fomento com resultado publicado (Sprint 8b).

Fomento à Cultura da Periferia (Lei 16.496/2016):
- edições 1ª a 8ª (2016–2023): planilha de transparência do site oficial do programa
  (fomentoaperiferia.prefeitura.sp.gov.br), com distrito e subprefeitura de cada projeto;
- 10ª edição (2025): lista final publicada pela SMC (área e macrorregião, sem distrito).

Cuidados LGPD: as saídas não trazem nomes de pessoas nem de coletivos — só contagens e
valores por território e ano. Projetos com vários distritos têm o valor dividido igualmente.
"""
from __future__ import annotations

import re
import unicodedata

import pandas as pd

from .config import pasta_dados
from .territorio_ouro import distritos

ANO_EDICAO = {1: 2016, 2: 2017, 3: 2018, 4: 2019, 5: 2020, 6: 2021, 7: 2022, 8: 2023, 9: 2024, 10: 2025}
APELIDOS = {"guaianazes": "guaianases", "jardim angela": "jardim angela", "m boi mirim": "jardim angela",
            "cidade lider": "cidade lider", "sao miguel paulista": "sao miguel",
            "itaim": "itaim paulista", "brasilandia": "brasilandia", "vila curuca": "vila curuca",
            "freguesia do o": "freguesia do o", "jardim sao luiz": "jardim sao luis",
            "jardim romano": "jardim helena", "penha de franca": "penha", "jd angela": "jardim angela",
            "vila brasilandia": "brasilandia", "sao luis": "jardim sao luis", "sao matues": "sao mateus",
            "arthur alvim": "artur alvim"}


def _norm(s) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return " ".join(re.sub(r"[^a-z ]", " ", s.lower()).split())


def _valor(v) -> float:
    if isinstance(v, (int, float)):
        return float(v)
    s = re.sub(r"[^\d,\.]", "", str(v))
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def fcp_planilha() -> pd.DataFrame:
    """Projetos selecionados das edições 1–8, um registro por projeto×distrito."""
    p = pasta_dados() / "01_bronze" / "politicas" / "editais" / "fcp_transp" / "Planilha_Transparencia_Site.xlsx"
    abas = pd.read_excel(p, sheet_name=None, header=None)
    dist = distritos().drop(columns="geometry")
    chave = {_norm(n): d for n, d in zip(dist["nome"], dist["distrito"])}
    linhas = []
    for aba, t in abas.items():
        m = re.match(r"(\d+)ª", aba)
        if not m:
            continue
        ed = int(m.group(1))
        cab = t.iloc[1].astype(str).str.strip().tolist()
        t = t.iloc[2:].copy()
        t.columns = cab
        col_d = next(c for c in cab if c.lower().startswith("distrito"))
        col_v = next(c for c in cab if c.lower().startswith("valor"))
        col_l = next((c for c in cab if c.lower().startswith("linguagem")), None)
        t = t[t[col_v].notna()]
        for i, r in enumerate(t.itertuples(index=False)):
            row = dict(zip(cab, r))
            nomes = [n for n in re.split(r",|;|/| e | - ", str(row[col_d])) if _norm(n)]
            cods = []
            for n in nomes:
                k = APELIDOS.get(_norm(n), _norm(n))
                cods.append(chave.get(k))
            cods = [c for c in cods if c] or [None]
            v = _valor(row[col_v])
            for c in cods:
                linhas.append(dict(programa="Fomento à Cultura da Periferia", edicao=ed,
                                   ano=ANO_EDICAO[ed], projeto=f"FCP{ed:02d}-{i + 1:03d}",
                                   linguagem=(str(row[col_l]).strip() if col_l else None),
                                   distrito=c, peso=1 / len(cods), valor=v / len(cods),
                                   distrito_original=str(row[col_d]).strip()))
    return pd.DataFrame(linhas)


def fcp_10a() -> pd.DataFrame:
    p = pasta_dados() / "01_bronze" / "politicas" / "editais" / "fcp_10ed_selecionados.csv"
    d = pd.read_csv(p, sep=";")
    d = d[d["status"] == "SELECIONADO"].copy()
    d["valor"] = d["valor"].map(_valor)
    return d.assign(programa="Fomento à Cultura da Periferia", edicao=10, ano=2025)[
        ["programa", "edicao", "ano", "area", "macroregiao", "valor"]]


def montar() -> dict[str, pd.DataFrame]:
    p = fcp_planilha()
    dist = distritos().drop(columns="geometry")[["distrito", "nome", "subprefeitura", "regiao"]]
    sem = p[p["distrito"].isna()]
    por_dist = (p.dropna(subset=["distrito"])
                .groupby(["distrito", "ano"]).agg(projetos=("peso", "sum"), valor=("valor", "sum"))
                .reset_index().merge(dist, on="distrito", how="left"))
    por_dist["projetos"] = por_dist["projetos"].round(2)
    por_dist["valor"] = por_dist["valor"].round(2)
    tot = (p.groupby("distrito", dropna=False).agg(fcp_projetos_2016_2023=("peso", "sum"),
                                                   fcp_valor_2016_2023=("valor", "sum")).reset_index())
    resumo_ed = p.groupby(["edicao", "ano"]).agg(projetos=("projeto", "nunique"),
                                                 valor=("valor", "sum")).reset_index()
    d10 = fcp_10a()
    resumo_10 = d10.groupby(["area", "macroregiao"]).agg(projetos=("valor", "size"),
                                                         valor=("valor", "sum")).reset_index()
    o = pasta_dados() / "03_ouro"
    por_dist.to_csv(o / "editais_fcp_distrito_ano_2016_2023.csv", index=False)
    tot.dropna(subset=["distrito"]).to_csv(o / "editais_fcp_distrito_total.csv", index=False)
    resumo_ed.to_csv(o / "editais_fcp_edicoes.csv", index=False)
    resumo_10.to_csv(o / "editais_fcp_10a_area_macroregiao.csv", index=False)
    return dict(itens=p, sem_distrito=sem, distrito_ano=por_dist, total=tot,
                edicoes=resumo_ed, ed10=resumo_10)
