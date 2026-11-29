"""Série 2016-2025 da PNAD Contínua: deflação, diferenças com o total e figura.

Uso: python -m src.pnad_serie   (lê _dados/02_prata/pnadc_<ano>_sp.parquet)
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

from src import config
from src.pnad import PESOS_REP

ANOS = [2016, 2017, 2018, 2019, 2022, 2023, 2024, 2025]
SIDRA_IPCA = "https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2266/p/201601-202512"


def deflatores(ano_base: int = 2025) -> pd.Series:
    """Fator para levar reais de cada ano à média do IPCA do ano-base."""
    dados = json.load(urllib.request.urlopen(SIDRA_IPCA, timeout=60))[1:]
    ipca = pd.DataFrame({"per": [d["D3C"] for d in dados],
                         "v": [float(d["V"]) for d in dados]})
    ipca["ano"] = ipca["per"].str[:4].astype(int)
    media = ipca.groupby("ano")["v"].mean()
    return media[ano_base] / media


def _rep(df: pd.DataFrame, func) -> tuple[float, np.ndarray]:
    return func(df, "V1032"), np.array([func(df, p) for p in PESOS_REP])


def _pct(cond):
    return lambda x, w: 100 * x.loc[cond(x), w].sum() / x[w].sum()


def _mediana(col):
    def f(x, w):
        d = x[[col, w]].dropna().sort_values(col)
        c = d[w].cumsum()
        return float(d.loc[c >= c.iloc[-1] / 2, col].iloc[0])
    return f


def estatisticas_ano(df: pd.DataFrame, fator: float) -> dict:
    cap = df[df["Capital"] == "35"].copy()
    cap["rend_real"] = cap["VD4016"] * fator
    occ, cult = cap[cap.ocupado], cap[cap.cultura]
    out = {}
    pares = {
        "informal": _pct(lambda x: x.informal),
        "conta_propria": _pct(lambda x: x.conta_propria),
        "contribui_prev": _pct(lambda x: x.VD4012 == "1"),
        "mediana_rend_real": _mediana("rend_real"),
    }
    for nome, f in pares.items():
        tc, rc = _rep(cult, f)
        tt, rt = _rep(occ, f)
        out[nome] = {"cultura": (tc, rc), "total": (tt, rt), "dif": (tc - tt, rc - rt)}
    return out


def agregado(anos=ANOS[4:]) -> pd.DataFrame:
    """Média 2022-2025 (amostras de 1ª visita de anos distintos ~ independentes)."""
    fat = deflatores()
    acum = {}
    for ano in anos:
        df = pd.read_parquet(config.pasta_dados() / config.PRATA / f"pnadc_{ano}_sp.parquet")
        for ind, d in estatisticas_ano(df, fat[ano]).items():
            for grupo, (t, r) in d.items():
                acum.setdefault((ind, grupo), []).append((t, np.sqrt(np.mean((r - t) ** 2))))
    linhas = []
    for (ind, grupo), v in acum.items():
        est = np.mean([a for a, _ in v])
        ep = np.sqrt(np.sum([e ** 2 for _, e in v])) / len(v)
        linhas.append({"indicador": ind, "grupo": grupo, "estimativa": est, "ep": ep,
                       "ic95_inf": est - 1.96 * ep, "ic95_sup": est + 1.96 * ep})
    return pd.DataFrame(linhas)


def figura(indicadores_csv: Path, destino: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    r = pd.read_csv(indicadores_csv)
    c = r[(r.territorio == "capital") & (r.indicador == "pct_cultura_no_total")].sort_values("ano")
    fig, ax = plt.subplots(figsize=(7, 3.6), dpi=200)
    ax.errorbar(c.ano.astype(str), c.estimativa, yerr=1.96 * c.ep, fmt="o", color="#1f4e79",
                ecolor="#9db7d5", elinewidth=3, capsize=0, markersize=6)
    for x, y in zip(c.ano.astype(str), c.estimativa):
        ax.annotate(f"{y:.1f}".replace(".", ","), (x, y), textcoords="offset points",
                    xytext=(9, -3), fontsize=8, color="#1f4e79")
    ax.set_ylim(0, 15)
    ax.set_ylabel("% dos ocupados")
    ax.set_title("Ocupados no setor cultural, cidade de São Paulo (% do total)",
                 loc="left", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e6e6e6")
    fig.text(0.01, 0.01, "Fonte: IBGE, PNAD Contínua anual, 1ª visita; recorte SIIC. "
             "Barras: IC 95%. 2020-2021 sem 1ª visita.", fontsize=7, color="#555")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(destino)


if __name__ == "__main__":
    base = config.pasta_dados() / config.OURO
    ag = agregado()
    ag.to_csv(base / "pnad_cultura_vs_total_2022_2025.csv", index=False)
    pd.set_option("display.width", 200)
    print(ag.round(2))
    figura(base / "pnad_indicadores_cultura_2016_2025.csv",
           config.RAIZ / "reports" / "figures" / "pnad_pct_cultura_capital.png")
