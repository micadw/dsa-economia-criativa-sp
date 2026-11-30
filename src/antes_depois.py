"""Antes e depois da chegada de políticas aos distritos (Sprint 9).

Desenho: diferenças em diferenças escalonadas, empilhadas por coorte, com os pesos
corretivos de Wing, Freedman e Hollingsworth (2024) (stacked DiD ponderado). Para cada ano de chegada g,
o "bloco" reúne os distritos tratados em g e os distritos nunca tratados, na janela
g-4..g+5. A regressão tem efeitos fixos de distrito×bloco e ano×bloco (opcionalmente
ano×área da Lei de Fomento×bloco) e erros-padrão agrupados por distrito.

Tratamentos (só fontes públicas):
- spcine: inauguração de sala do Circuito Spcine (coorte de 2016);
- equip_smc: primeira inauguração de biblioteca, casa de cultura, centro cultural,
  teatro, escola de arte ou estúdio criativo da SMC a partir de 2011 (coortes 2012–2021);
- fcp: primeiro projeto do Fomento à Cultura da Periferia no distrito (2016–2021).

Desfechos (CNPJ, sem supressão, só uso interno): aberturas por 10 mil habitantes,
participação do grau nas aberturas totais. Resultados são associação condicional,
não efeito causal garantido: a escolha dos lugares não é aleatória.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .config import pasta_dados
from .territorio import ler_texto, parse_saida

JANELA = (-4, 5)
TIPOS_EQUIP = {"Biblioteca", "Casa de Cultura", "Centro Cultural", "Teatro", "Escola de arte",
               "Estúdio Criativo"}


def painel_desfechos() -> pd.DataFrame:
    """Distrito × ano (2010–2025), aberturas por grau, sem supressão."""
    d = pasta_dados()
    _, ser, pop = parse_saida(ler_texto(d / "01_bronze" / "cnpj_territorio_202605.txt"))
    ab = ser[(ser["medida"] == "aberturas") & (ser["distrito"] != "sem_distrito")]
    w = ab.pivot_table(index=["distrito", "ano"], columns="grupo", values="valor", aggfunc="sum").reset_index()
    w = w.merge(pop, on="distrito")
    pol = pd.read_csv(d / "03_ouro" / "politicas_distrito.csv", dtype={"distrito": str})
    w = w.merge(pol[["distrito", "area_fomento_periferia"]], on="distrito", how="left")
    for g in ["nucleo", "criativa", "ampliada", "total"]:
        w[f"{g}_10k"] = w[g] / w["pop"] * 1e4
    w["pct_nucleo"] = w["nucleo"] / w["total"] * 100
    return w


def tratamentos() -> dict[str, pd.Series]:
    """Ano da primeira chegada por distrito, para cada política."""
    o = pasta_dados() / "03_ouro"
    c = pd.read_csv(o / "politicas_smc_chegadas_2000_2025.csv", dtype={"distrito": str})
    f = pd.read_csv(o / "editais_fcp_distrito_ano_2016_2023.csv", dtype={"distrito": str})
    out = {}
    sp = c[c["tipo"].str.startswith("Sala de cinema")]
    out["spcine"] = sp.groupby("distrito")["ano_inauguracao"].min()
    eq = c[c["tipo"].isin(TIPOS_EQUIP) & (c["ano_inauguracao"] >= 2011)]
    out["equip_smc"] = eq.groupby("distrito")["ano_inauguracao"].min()
    out["fcp"] = f.groupby("distrito")["ano"].min()
    return out


def empilhar(painel: pd.DataFrame, primeiro: pd.Series, coortes) -> pd.DataFrame:
    """Monta os blocos: tratados da coorte g + nunca tratados, janela g-4..g+5."""
    nunca = set(painel["distrito"]) - set(primeiro.index)
    blocos = []
    for g in coortes:
        trat = set(primeiro[primeiro == g].index)
        if not trat:
            continue
        b = painel[painel["distrito"].isin(trat | nunca)
                   & painel["ano"].between(g + JANELA[0], g + JANELA[1])].copy()
        b["bloco"] = g
        b["tratado"] = b["distrito"].isin(trat).astype(int)
        b["rel"] = b["ano"] - g
        blocos.append(b)
    s = pd.concat(blocos, ignore_index=True)
    # pesos corretivos do stacked DiD (Wing, Freedman e Hollingsworth, 2024)
    n_b = s.groupby(["bloco", "tratado"])["distrito"].nunique().unstack(fill_value=0)
    nt, nc = n_b[1].sum(), n_b[0].sum()
    q = (n_b[1] / nt) / (n_b[0] / nc)
    s["peso"] = np.where(s["tratado"] == 1, 1.0, s["bloco"].map(q))
    s["dist_b"] = s["distrito"] + "_" + s["bloco"].astype(str)
    s["ano_b"] = s["ano"].astype(str) + "_" + s["bloco"].astype(str)
    s["ano_area_b"] = s["ano_b"] + "_" + s["area_fomento_periferia"].astype(str)
    return s


def _absorver(X: np.ndarray, grupos: list[np.ndarray], w: np.ndarray, it: int = 500,
              tol: float = 1e-10) -> np.ndarray:
    """Remove efeitos fixos por projeções alternadas ponderadas (Gaure, 2013)."""
    X = X.astype(float).copy()
    for _ in range(it):
        antes = X.copy()
        for g in grupos:
            medias = np.zeros((g.max() + 1, X.shape[1]))
            np.add.at(medias, g, X * w[:, None])
            cont = np.bincount(g, weights=w, minlength=g.max() + 1)[:, None]
            X -= (medias / np.maximum(cont, 1e-12))[g]
        if np.max(np.abs(X - antes)) < tol:
            break
    return X


def _ols_cluster(y: np.ndarray, X: np.ndarray, cl: np.ndarray, gl_fe: int, w: np.ndarray):
    sw = np.sqrt(w)
    y, X = y * sw, X * sw[:, None]
    XtX_inv = np.linalg.pinv(X.T @ X)
    b = XtX_inv @ X.T @ y
    u = y - X @ b
    n, k = X.shape
    G = cl.max() + 1
    meat = np.zeros((k, k))
    for g in range(G):
        idx = cl == g
        sg = X[idx].T @ u[idx]
        meat += np.outer(sg, sg)
    c = G / (G - 1) * (n - 1) / max(n - k - gl_fe, 1)
    V = c * XtX_inv @ meat @ XtX_inv
    return b, V


def estimar(s: pd.DataFrame, y: str, fe_area: bool = False) -> dict:
    """Event study (ref. t=-1) e DiD agregado (pós × tratado), FE absorvidos."""
    from scipy import stats
    s = s.dropna(subset=[y]).reset_index(drop=True)
    rels = [r for r in range(JANELA[0], JANELA[1] + 1) if r != -1]
    E = np.column_stack([((s["rel"] == r) & (s["tratado"] == 1)).astype(float) for r in rels])
    P = ((s["rel"] >= 0) & (s["tratado"] == 1)).astype(float).to_numpy()[:, None]
    g1 = s["dist_b"].astype("category").cat.codes.to_numpy().astype(np.int64)
    g2 = s["ano_area_b" if fe_area else "ano_b"].astype("category").cat.codes.to_numpy().astype(np.int64)
    cl = s["distrito"].astype("category").cat.codes.to_numpy().astype(np.int64)
    gl = int(g1.max()) + int(g2.max()) + 1
    w = s["peso"].to_numpy()
    Z = _absorver(np.column_stack([s[y].to_numpy(), E, P]), [g1, g2], w)
    yd, Ed, Pd = Z[:, 0], Z[:, 1:1 + len(rels)], Z[:, -1:]
    b, V = _ols_cluster(yd, Ed, cl, gl, w)
    ep = np.sqrt(np.clip(np.diag(V), 0, None))
    es = pd.DataFrame(dict(rel=rels, coef=b, ep=ep))
    es = pd.concat([es, pd.DataFrame([dict(rel=-1, coef=0.0, ep=0.0)])]).sort_values("rel")
    G = cl.max() + 1
    ipre = [i for i, r in enumerate(rels) if r < -1]
    bp, Vp = b[ipre], V[np.ix_(ipre, ipre)]
    wald = float(bp @ np.linalg.pinv(Vp) @ bp) / len(ipre)
    p_pre = float(1 - stats.f.cdf(wald, len(ipre), G - 1))
    b2, V2 = _ols_cluster(yd, Pd, cl, gl, w)
    did, ep2 = float(b2[0]), float(np.sqrt(V2[0, 0]))
    p = float(2 * (1 - stats.t.cdf(abs(did / ep2), G - 1))) if ep2 > 0 else np.nan
    pre = s[(s["tratado"] == 1) & (s["rel"] < 0)][y].mean()
    return dict(es=es, did=did, ep=ep2, p=p, media_pre=pre, p_pre=p_pre,
                n_trat=s.loc[s["tratado"] == 1, "distrito"].nunique(),
                n_ctrl=s.loc[s["tratado"] == 0, "distrito"].nunique())


ESPECS = {
    "spcine": dict(rotulo="Sala do Circuito Spcine", coortes=[2016]),
    "equip_smc": dict(rotulo="Novo equipamento cultural da SMC", coortes=range(2012, 2022)),
    "fcp": dict(rotulo="Primeiro projeto do Fomento à Periferia", coortes=range(2016, 2022)),
}
DESFECHOS = {
    "nucleo_10k": "Aberturas no núcleo por 10 mil hab.",
    "pct_nucleo": "% do núcleo nas aberturas totais",
    "criativa_10k": "Aberturas na criativa por 10 mil hab.",
    "ampliada_10k": "Aberturas na ampliada por 10 mil hab.",
}


def rodar() -> dict[str, pd.DataFrame]:
    p = painel_desfechos()
    t = tratamentos()
    linhas, curvas = [], []
    for k, spec in ESPECS.items():
        s = empilhar(p, t[k], spec["coortes"])
        # FCP: comparar só dentro das áreas elegíveis (2 e 3) para tratar a focalização
        if k == "fcp":
            s = s[s["area_fomento_periferia"].isin([2, 3])]
        for y, rot in DESFECHOS.items():
            for fe_area in (False, True):
                r = estimar(s, y, fe_area)
                linhas.append(dict(politica=k, politica_rotulo=spec["rotulo"], desfecho=y,
                                   desfecho_rotulo=rot, fe_ano_area=fe_area,
                                   did=r["did"], ep=r["ep"], p=r["p"],
                                   ic95_inf=r["did"] - 1.96 * r["ep"], ic95_sup=r["did"] + 1.96 * r["ep"],
                                   media_pre_tratados=r["media_pre"],
                                   efeito_pct=r["did"] / r["media_pre"] * 100 if r["media_pre"] else np.nan,
                                   p_pretendencia=r["p_pre"], n_tratados=r["n_trat"], n_controles=r["n_ctrl"]))
                curvas.append(r["es"].assign(politica=k, desfecho=y, fe_ano_area=fe_area))
    res = pd.DataFrame(linhas)
    cur = pd.concat(curvas, ignore_index=True)
    cur["ic95_inf"] = cur["coef"] - 1.96 * cur["ep"]
    cur["ic95_sup"] = cur["coef"] + 1.96 * cur["ep"]
    o = pasta_dados() / "03_ouro"
    res.round(4).to_csv(o / "antes_depois_resultados.csv", index=False)
    cur.round(4).to_csv(o / "antes_depois_event_study.csv", index=False)
    return dict(resultados=res, curvas=cur)
