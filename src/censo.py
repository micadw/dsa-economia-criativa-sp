"""Censo 2022 (amostra) via API do Sidra: posição na ocupação × seção de atividade.

Os microdados públicos do Censo 2022 não trazem município nem ocupação/atividade
detalhadas (Notas metodológicas 05/2026); o acesso controlado traz, mediante
cadastro e termo de compromisso. Aqui usamos a tabela 10262 (nível município).
"""
from __future__ import annotations

import json
import urllib.request

import pandas as pd

API = "https://servicodados.ibge.gov.br/api/v3/agregados"
INFORMAIS = [
    "Conta própria sem CNPJ",
    "Empregado no setor privado, exclusive trabalhador doméstico - sem carteira de trabalho assinada",
    "Empregador sem CNPJ",
    "Trabalhador doméstico (inclusive diarista) - sem carteira de trabalho assinada",
    "Trabalhador familiar auxiliar",
]


def tabela_10262(municipio: str = "3550308") -> pd.DataFrame:
    meta = json.load(urllib.request.urlopen(f"{API}/10262/metadados", timeout=120))
    secoes = ",".join(str(c["id"]) for c in meta["classificacoes"][1]["categorias"])
    url = (f"{API}/10262/periodos/2022/variaveis/4090?localidades=N6[{municipio}]"
           f"&classificacao=11913[all]|11805[{secoes}]")
    dados = json.load(urllib.request.urlopen(url, timeout=180))
    linhas = []
    for r in dados[0]["resultados"]:
        cl = {c["id"]: list(c["categoria"].values())[0] for c in r["classificacoes"]}
        linhas.append((cl["11805"], cl["11913"], r["series"][0]["serie"]["2022"]))
    df = pd.DataFrame(linhas, columns=["secao", "posicao", "pessoas"])
    df["pessoas"] = pd.to_numeric(df["pessoas"], errors="coerce").fillna(0)
    return df


def indicadores(df: pd.DataFrame) -> pd.DataFrame:
    p = df.pivot(index="posicao", columns="secao", values="pessoas")
    tot = p.loc["Total"]
    return pd.DataFrame({
        "ocupados": tot,
        "pct_conta_propria": 100 * p.loc["Conta própria (sem empregados)"] / tot,
        "pct_cp_sem_cnpj": 100 * p.loc["Conta própria sem CNPJ"] / tot,
        "pct_informal": 100 * p.loc[INFORMAIS].sum() / tot,
    })
