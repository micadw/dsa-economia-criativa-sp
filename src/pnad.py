"""PNAD Contínua anual (1ª visita): coleta, leitura e indicadores do setor cultural.

Recorte do SIIC/IBGE (ref/pnad_recorte_siic.csv): ocupado no setor cultural é quem
trabalha numa das 21 atividades culturais (CNAE-Domiciliar, V4013) ou exerce uma das
50 ocupações culturais (COD, V4010), no trabalho principal.

Erros-padrão pelos 200 pesos replicados (bootstrap) que o IBGE publica:
    var = (1/R) * soma((theta_r - theta)^2)
"""
from __future__ import annotations

import io
import re
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

BASE = (
    "https://ftp.ibge.gov.br/Trabalho_e_Rendimento/"
    "Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Anual/Microdados/Visita/Visita_1/"
)
RAIZ = Path(__file__).resolve().parents[1]
RECORTE = RAIZ / "ref" / "pnad_recorte_siic.csv"

VARIAVEIS = [
    "Ano", "UF", "Capital", "V1032",
    "VD4002", "V4010", "V4013", "VD4009", "VD4012", "V4019",
    "VD4016", "VD4019", "V2007", "V2010", "VD3004",
]
N_REP = 200
PESOS_REP = [f"V1032{i:03d}" for i in range(1, N_REP + 1)]


# ---------- coleta ----------
def listar(subpasta: str) -> list[str]:
    html = urllib.request.urlopen(BASE + subpasta, timeout=60).read().decode("latin-1")
    return sorted(set(re.findall(r'href="([^"/?]+\.(?:zip|txt|xls))"', html)))


def arquivos_do_ano(ano: int) -> tuple[str, str]:
    dados = [a for a in listar("Dados/") if f"PNADC_{ano}_" in a][0]
    layout = [a for a in listar("Documentacao/") if a.startswith(f"input_PNADC_{ano}")][0]
    return dados, layout


def baixar(ano: int, destino: Path) -> tuple[Path, Path]:
    destino.mkdir(parents=True, exist_ok=True)
    dados, layout = arquivos_do_ano(ano)
    saida = []
    for nome, sub in ((dados, "Dados/"), (layout, "Documentacao/")):
        alvo = destino / nome
        if not alvo.exists():
            urllib.request.urlretrieve(BASE + sub + nome, alvo)
        saida.append(alvo)
    return saida[0], saida[1]


# ---------- leitura ----------
def ler_layout(caminho: Path) -> pd.DataFrame:
    texto = caminho.read_text(encoding="latin-1")
    linhas = re.findall(r"@(\d+)\s+(\w+)\s+\$?(\d+)\.", texto)
    df = pd.DataFrame(linhas, columns=["inicio", "variavel", "tamanho"]).astype(
        {"inicio": int, "tamanho": int}
    )
    df["fim"] = df["inicio"] + df["tamanho"] - 1
    return df


def ler_microdados(zip_dados: Path, layout: pd.DataFrame, uf: str = "35",
                   pesos_rep: bool = True) -> pd.DataFrame:
    """Lê só as linhas da UF e as colunas necessárias (economiza memória)."""
    cols = VARIAVEIS + (PESOS_REP if pesos_rep else [])
    sel = layout[layout["variavel"].isin(cols)].reset_index(drop=True)
    pos_uf = layout.loc[layout["variavel"] == "UF"].iloc[0]
    a, b = pos_uf["inicio"] - 1, pos_uf["fim"]
    registros = []
    with zipfile.ZipFile(zip_dados) as z:
        nome = [n for n in z.namelist() if n.lower().endswith(".txt")][0]
        with z.open(nome) as f:
            for linha in io.TextIOWrapper(f, encoding="latin-1"):
                if linha[a:b] == uf:
                    registros.append(
                        [linha[i - 1:j].strip() for i, j in zip(sel["inicio"], sel["fim"])]
                    )
    df = pd.DataFrame(registros, columns=sel["variavel"])
    num = ["V1032", "VD4016", "VD4019"] + (PESOS_REP if pesos_rep else [])
    df[num] = df[num].apply(pd.to_numeric, errors="coerce")
    return df


# ---------- recorte e indicadores ----------
def marcar_cultura(df: pd.DataFrame) -> pd.DataFrame:
    r = pd.read_csv(RECORTE, dtype=str)
    ativ = set(r.loc[r.tipo == "atividade_cnae_dom", "codigo"])
    ocup = set(r.loc[r.tipo == "ocupacao_cod", "codigo"])
    df = df.copy()
    df["ocupado"] = df["VD4002"] == "1"
    df["ativ_cultural"] = df["V4013"].isin(ativ)
    df["ocup_cultural"] = df["V4010"].isin(ocup)
    df["cultura"] = df["ocupado"] & (df["ativ_cultural"] | df["ocup_cultural"])
    # tipologia (tridente): criativo no setor, criativo fora do setor, apoio no setor
    df["tipo_cultura"] = np.select(
        [df.ativ_cultural & df.ocup_cultural, ~df.ativ_cultural & df.ocup_cultural,
         df.ativ_cultural & ~df.ocup_cultural],
        ["ocupação cultural em atividade cultural",
         "ocupação cultural em outra atividade",
         "outra ocupação em atividade cultural"], default="")
    df.loc[~df["cultura"], "tipo_cultura"] = ""
    # informalidade, definição do IBGE
    pos, cnpj = df["VD4009"], df["V4019"]
    df["informal"] = df["ocupado"] & (
        pos.isin(["02", "04", "10"])
        | (pos.isin(["07", "09"]) & (cnpj == "2"))
    )
    df["conta_propria"] = df["ocupado"] & (pos == "09")
    return df


def _estimar(df: pd.DataFrame, func) -> tuple[float, float]:
    theta = func(df, "V1032")
    reps = np.array([func(df, p) for p in PESOS_REP if p in df.columns])
    ep = float(np.sqrt(np.mean((reps - theta) ** 2))) if len(reps) else np.nan
    return float(theta), ep


def indicadores(df: pd.DataFrame, filtro_capital: str | None = "35") -> pd.DataFrame:
    """Indicadores do setor cultural para a capital (ou UF inteira se None)."""
    if filtro_capital:
        df = df[df["Capital"] == filtro_capital]
    occ = df[df["ocupado"]]
    cult = df[df["cultura"]]

    def soma(d, cond=None):
        return lambda x, w: x.loc[cond(x) if cond else slice(None), w].sum()

    linhas = {}
    linhas["ocupados_total"] = _estimar(occ, lambda x, w: x[w].sum())
    linhas["ocupados_cultura"] = _estimar(cult, lambda x, w: x[w].sum())
    linhas["pct_cultura_no_total"] = _estimar(
        occ, lambda x, w: 100 * x.loc[x.cultura, w].sum() / x[w].sum())
    linhas["pct_informal_cultura"] = _estimar(
        cult, lambda x, w: 100 * x.loc[x.informal, w].sum() / x[w].sum())
    linhas["pct_informal_total"] = _estimar(
        occ, lambda x, w: 100 * x.loc[x.informal, w].sum() / x[w].sum())
    linhas["pct_conta_propria_cultura"] = _estimar(
        cult, lambda x, w: 100 * x.loc[x.conta_propria, w].sum() / x[w].sum())
    linhas["pct_conta_propria_total"] = _estimar(
        occ, lambda x, w: 100 * x.loc[x.conta_propria, w].sum() / x[w].sum())
    rend = lambda x, w: (x["VD4016"] * x[w]).sum() / x.loc[x["VD4016"].notna(), w].sum()
    linhas["rend_medio_cultura"] = _estimar(cult[cult.VD4016.notna()], rend)
    linhas["rend_medio_total"] = _estimar(occ[occ.VD4016.notna()], rend)
    for t in [t for t in cult["tipo_cultura"].unique() if t]:
        linhas[f"pct_tipo: {t}"] = _estimar(
            cult, lambda x, w, t=t: 100 * x.loc[x.tipo_cultura == t, w].sum() / x[w].sum())

    out = pd.DataFrame(linhas, index=["estimativa", "ep"]).T
    out["cv_pct"] = 100 * out["ep"] / out["estimativa"].abs()
    out["ic95_inf"] = out["estimativa"] - 1.96 * out["ep"]
    out["ic95_sup"] = out["estimativa"] + 1.96 * out["ep"]
    out["n_amostra_cultura"] = len(cult)
    return out
