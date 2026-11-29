"""Monta a tabela de PIB cultural e criativo estimado a partir dos arquivos ouro.

Uso: python -m src.pib_criativo   (usa a tabela-mestra de src.config)
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from src import config, contas


def montar(versao: str = "v1") -> pd.DataFrame:
    ouro = config.pasta_dados() / config.OURO
    bronze = config.pasta_dados() / config.BRONZE / "ibge"
    tm = pd.read_csv(config.TABELA_MESTRA, dtype=str)
    pib = contas.ler_pib(bronze / "pib_5938_sp.json")["pib"]
    g = contas.cempre_por_grupo(contas.ler_cempre(bronze / "cempre_9528_sp.json"), tm)
    g.to_csv(ouro / f"cempre_capital_grupos_2022_2024_{versao}.csv", index=False)
    tot = g[g.dim == "total"].set_index("ano").salarios_mil
    part = []
    for ano in (2022, 2023):
        gg = g[g.ano == ano]

        def s(grupos, dim):
            return 100 * gg[(gg.dim == dim) & gg.grupo.isin(grupos)].salarios_mil.sum() / tot[ano]

        part += [dict(ano=ano, recorte="amplo", fonte="CEMPRE", pct=s(["ampliada", "criativa", "núcleo"], "grau")),
                 dict(ano=ano, recorte="núcleo + indústria criativa", fonte="CEMPRE", pct=s(["criativa", "núcleo"], "grau")),
                 dict(ano=ano, recorte="núcleo cultural", fonte="CEMPRE", pct=s(["núcleo"], "grau"))]
        for a in ["Tecnologia", "Mídias", "Consumo", "Cultura"]:
            part.append(dict(ano=ano, recorte=f"área {a}", fonte="CEMPRE", pct=s([a], "area")))
    r = pd.read_csv(ouro / f"rais_capital_agregado_2015_2025_{versao}.csv", sep=";")
    for ano in (2022, 2023):
        rr = r[(r.ano == ano) & (r.dim == "grau")].set_index("grupo").massa_dez
        part += [dict(ano=ano, recorte="amplo", fonte="RAIS", pct=100 * rr[["ampliada", "criativa", "nucleo"]].sum() / rr.sum()),
                 dict(ano=ano, recorte="núcleo + indústria criativa", fonte="RAIS", pct=100 * rr[["criativa", "nucleo"]].sum() / rr.sum()),
                 dict(ano=ano, recorte="núcleo cultural", fonte="RAIS", pct=100 * rr["nucleo"] / rr.sum())]
    p = pd.read_csv(ouro / "pnad_participacao_renda_trabalho_2022_2025.csv")
    for ano in (2022, 2023):
        v = p[(p.ano == ano) & (p.indicador == "pct_renda_trabalho_cultura_total")].iloc[0]
        part.append(dict(ano=ano, recorte="amplo + ocupações culturais, com informais (recorte SIIC/PNAD)",
                         fonte="PNAD", pct=v.estimativa, ep=v.ep))
    est = contas.estimar_pib(pib, pd.DataFrame(part))
    est["ic_inf_bi"] = (est.pct - 1.96 * est.ep) / 100 * est.pib_mil / 1e6
    est["ic_sup_bi"] = (est.pct + 1.96 * est.ep) / 100 * est.pib_mil / 1e6
    est.to_csv(ouro / f"pib_cultural_criativo_estimado_2022_2023_{versao}.csv", index=False)
    return est


if __name__ == "__main__":
    pd.set_option("display.width", 200)
    print(montar()[["ano", "recorte", "fonte", "pct", "pib_estimado_bi", "ic_inf_bi", "ic_sup_bi"]].round(2).to_string())
