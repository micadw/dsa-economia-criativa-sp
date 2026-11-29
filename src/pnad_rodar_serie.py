"""Roda a série 2016-2025 (baixa, lê, recorta e grava prata/ouro). Uso: python -m src.pnad_rodar_serie"""
import pandas as pd
from src import pnad
from src import config
R=config.pasta_dados()
out=[]
for ano in [2016,2017,2018,2019,2022,2023,2024,2025]:
    z,l = pnad.baixar(ano, R/'01_bronze'/'pnadc')
    df = pnad.marcar_cultura(pnad.ler_microdados(z, pnad.ler_layout(l)))
    df.to_parquet(R/'02_prata'/f'pnadc_{ano}_sp.parquet')
    for terr,cap in (('capital','35'),('estado',None)):
        ind = pnad.indicadores(df, cap).reset_index().rename(columns={'index':'indicador'})
        ind['ano']=ano; ind['territorio']=terr; out.append(ind)
    print(ano, 'ok', flush=True)
res=pd.concat(out); res.to_csv(R/'03_ouro'/'pnad_indicadores_cultura_2016_2025.csv', index=False)
