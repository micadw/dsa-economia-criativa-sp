# Economia criativa na cidade de São Paulo: trabalho formal, trabalho total e empresas

Estudo independente, com dados públicos, sobre o tamanho e a composição da economia
cultural e criativa da capital paulista. Mede o setor por três caminhos e cruza os
resultados:

| Pilar | Base | Pergunta |
| --- | --- | --- |
| 1. Trabalho formal | RAIS + Novo Caged (MTE) | Quantos vínculos, quanto pagam, em que ocupações |
| 2. Trabalho total | PNAD Contínua (IBGE) + CNPJ/MEI (RFB) | Quanto do setor está fora da carteira |
| 3. Empresas e valor | CEMPRE, PIB dos Municípios (IBGE); renúncia de ISS publicada (PMSP) | Quantas empresas, quanto do PIB, quanto de incentivo |

Palavras-chave: economia criativa; indústrias culturais; mercado de trabalho;
informalidade; São Paulo; RAIS; PNAD Contínua.

**Status:** texto para discussão v0.9 e painel interativo (Sprint 7). Tabela-mestra v1 (71 classes).

**Painel:** <https://micadw.github.io/dsa-economia-criativa-sp/> — trabalho (PNAD), emprego formal (RAIS), empresas por distrito e subprefeitura (CNPJ) e PIB estimado, com download dos dados. Ver [docs/plano-sprints.md](docs/plano-sprints.md).

## Como reproduzir

1. `pip install -r requirements.txt`
2. Tabela-mestra: `python -m src.tabela_mestra <siic_notas_tecnicas.pdf> ref/tabela_mestra_v0.csv`
3. Notebooks na ordem numérica (abrem no Colab):
   - `001_tabela_mestra` [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/micadw/dsa-economia-criativa-sp/blob/main/notebooks/001_tabela_mestra.ipynb)
   - `002_pnad_capital` [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/micadw/dsa-economia-criativa-sp/blob/main/notebooks/002_pnad_capital.ipynb)
   - `003_rais_capital` [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/micadw/dsa-economia-criativa-sp/blob/main/notebooks/003_rais_capital.ipynb)

Dados brutos e intermediários ficam no Drive (ver [data/README.md](data/README.md)),
nunca no git.

## Estrutura

```
ref/          tabela-mestra de classificação (CNAE × SIIC × Firjan × CNAE-Dom × ISS)
src/          funções reutilizáveis (coleta, recorte, indicadores)
notebooks/    exploração e figuras, um por pilar
reports/      relatórios de sprint (formato de post) e figuras
paper/        texto para discussão (.qmd) e refs.bib
docs/         arquitetura e plano de sprints
```

## Aviso institucional

Projeto pessoal com dados abertos; não representa posição oficial da Prefeitura de
São Paulo nem de seus órgãos. Não usa informação obtida no exercício de cargo público.
Dados fiscais com sigilo (ISS por código de serviço) ficam fora deste repositório.

Código: MIT. Textos: CC BY 4.0.
