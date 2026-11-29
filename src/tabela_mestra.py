"""Tabela-mestra de classificação das atividades culturais e criativas.

Parte do Quadro 1 das Notas Técnicas do SIIC/IBGE (72 classes CNAE 2.0,
atividades culturais centrais e periféricas) e acrescenta colunas de
correspondência com:

- segmentos e áreas da Firjan (13 segmentos, 4 áreas) — proposta a validar;
- grau (núcleo, criativa, ampliada);
- CNAE-Domiciliar (PNAD Contínua) e códigos de serviço do ISS — preenchidos
  nos sprints seguintes.

Uso:
    python -m src.tabela_mestra <caminho/siic_notas_tecnicas.pdf> ref/tabela_mestra_v0.csv
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

PADRAO_CLASSE = re.compile(r"(\d{2}\.\d{2}-\d) - (.+)")

# Domínio cultural do SIIC por classe (conforme Quadro 1). O PDF quebra o
# rótulo do domínio em linhas, então a atribuição é feita por lista explícita.
DOMINIOS = {
    "A. Patrimônio natural e cultural": ["91.02-3", "91.03-1"],
    "B. Apresentações artísticas e celebrações": [
        "32.20-5", "47.56-3", "47.62-8", "59.20-1", "90.01-9", "90.02-7",
        "90.03-5", "94.93-6",
    ],
    "C. Artes visuais e artesanato": [
        "32.11-6", "32.12-4", "32.40-0", "47.83-1", "74.20-0",
    ],
    "D. Livro e imprensa": [
        "46.47-8", "47.61-0", "58.11-5", "58.12-3", "58.13-1", "58.21-2",
        "58.22-1", "58.23-9", "63.91-7", "63.99-2", "91.01-5",
    ],
    "E. Mídias audiovisuais e interativas": [
        "59.11-1", "59.12-0", "59.13-8", "59.14-6", "60.10-1", "60.21-7",
        "60.22-5", "61.41-8", "61.42-6", "61.43-4", "61.90-6", "63.19-4",
        "77.22-5",
    ],
    "F. Design e serviços criativos": [
        "71.11-1", "73.11-4", "73.19-0", "74.10-2", "77.23-3",
    ],
    "H. Esportes e recreação": ["93.21-2", "93.29-8"],
    "Educação e capacitação": ["85.92-9", "85.93-7"],
}

# Proposta de correspondência com os segmentos da Firjan. A Firjan não
# publica a lista de códigos no relatório; validar com o Painel de Dados ou
# pedido à equipe do Mapeamento. status_validacao = "proposta".
FIRJAN = {
    "91.02-3": ("Cultura", "Patrimônio e Artes"),
    "91.03-1": ("Cultura", "Patrimônio e Artes"),
    "91.01-5": ("Cultura", "Patrimônio e Artes"),
    "90.02-7": ("Cultura", "Patrimônio e Artes"),
    "32.20-5": ("Cultura", "Música"),
    "47.56-3": ("Cultura", "Música"),
    "47.62-8": ("Cultura", "Música"),
    "59.20-1": ("Cultura", "Música"),
    "90.01-9": ("Cultura", "Artes Cênicas"),
    "90.03-5": ("Cultura", "Artes Cênicas"),
    "94.93-6": ("Cultura", "Expressões Culturais"),
    "85.92-9": ("Cultura", "Expressões Culturais"),
    "32.11-6": ("Consumo", "Moda"),
    "32.12-4": ("Consumo", "Moda"),
    "47.83-1": ("Consumo", "Moda"),
    "77.23-3": ("Consumo", "Moda"),
    "32.40-0": ("Consumo", "Design"),
    "74.10-2": ("Consumo", "Design"),
    "71.11-1": ("Consumo", "Arquitetura"),
    "73.11-4": ("Consumo", "Publicidade & Marketing"),
    "73.19-0": ("Consumo", "Publicidade & Marketing"),
    "73.12-2": ("Consumo", "Publicidade & Marketing"),
    "74.20-0": ("Mídias", "Audiovisual"),
    "59.11-1": ("Mídias", "Audiovisual"),
    "59.12-0": ("Mídias", "Audiovisual"),
    "59.13-8": ("Mídias", "Audiovisual"),
    "59.14-6": ("Mídias", "Audiovisual"),
    "60.10-1": ("Mídias", "Audiovisual"),
    "60.21-7": ("Mídias", "Audiovisual"),
    "60.22-5": ("Mídias", "Audiovisual"),
    "77.22-5": ("Mídias", "Audiovisual"),
    "58.11-5": ("Mídias", "Editorial"),
    "58.12-3": ("Mídias", "Editorial"),
    "58.13-1": ("Mídias", "Editorial"),
    "58.21-2": ("Mídias", "Editorial"),
    "58.22-1": ("Mídias", "Editorial"),
    "58.23-9": ("Mídias", "Editorial"),
    "63.91-7": ("Mídias", "Editorial"),
    "46.47-8": ("Mídias", "Editorial"),
    "47.61-0": ("Mídias", "Editorial"),
    "62.01-5": ("Tecnologia", "TIC"),
    "62.02-3": ("Tecnologia", "TIC"),
    "62.03-1": ("Tecnologia", "TIC"),
    "63.11-9": ("Tecnologia", "TIC"),
    "63.19-4": ("Tecnologia", "TIC"),
    "63.99-2": ("Tecnologia", "TIC"),
}

# Classes de comércio, fabricação de equipamentos, telecom e recreação ficam
# na economia criativa ampliada; criação e produção simbólica, no núcleo.
NUCLEO = {
    "90.01-9", "90.02-7", "90.03-5", "91.01-5", "91.02-3", "59.11-1",
    "59.12-0", "59.20-1", "58.11-5", "74.20-0", "74.10-2", "71.11-1",
    "73.11-4", "94.93-6", "85.92-9",
}


def extrair_classes(pdf: Path) -> pd.DataFrame:
    """Lê o Quadro 1 do PDF de Notas Técnicas do SIIC e devolve as classes."""
    import pdfplumber

    linhas = []
    with pdfplumber.open(pdf) as doc:
        for pagina in doc.pages:
            texto = pagina.extract_text() or ""
            if "Quadro 1" not in texto:
                continue
            centrais = True
            for linha in texto.splitlines():
                if "Atividades Culturais Periféricas" in linha:
                    centrais = False
                m = PADRAO_CLASSE.search(linha)
                if m:
                    linhas.append(
                        {
                            "cnae_classe": m.group(1),
                            "descricao": m.group(2).strip(),
                            "siic_tipo": "central" if centrais else "periférica",
                        }
                    )
    return pd.DataFrame(linhas).drop_duplicates("cnae_classe")


def montar(pdf: Path) -> pd.DataFrame:
    df = extrair_classes(pdf)
    dominio = {c: d for d, cs in DOMINIOS.items() for c in cs}
    df["siic_dominio"] = df["cnae_classe"].map(dominio).fillna(
        "Equipamentos e materiais de apoio"
    )
    df["firjan_area"] = df["cnae_classe"].map(lambda c: FIRJAN.get(c, (None, None))[0])
    df["firjan_segmento"] = df["cnae_classe"].map(lambda c: FIRJAN.get(c, (None, None))[1])
    df["grau"] = df.apply(
        lambda r: "núcleo" if r.cnae_classe in NUCLEO
        else ("criativa" if pd.notna(r.firjan_segmento) else "ampliada"),
        axis=1,
    )
    df["cnae_dom"] = None          # Sprint 1 (PNAD Contínua)
    df["iss_codigos"] = None       # Sprint 4 (Anexo 2 da IN SF/Surem 08/2011)
    df["status_validacao"] = "proposta"
    df["cnae_subclasse_prefixo"] = df["cnae_classe"].str.replace(r"\D", "", regex=True)
    return df.sort_values("cnae_classe").reset_index(drop=True)


if __name__ == "__main__":
    origem, destino = Path(sys.argv[1]), Path(sys.argv[2])
    tabela = montar(origem)
    assert len(tabela) == 72, f"esperava 72 classes, veio {len(tabela)}"
    tabela.to_csv(destino, index=False)
    print(tabela.groupby(["siic_tipo", "grau"]).size())
