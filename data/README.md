# Dados

Nada de dado bruto no git. Pastas no Drive (`2_PESQUISA/02_PROJETOS-PESQUISA-MODELAGEM/ECONOMIA-CRIATIVA-SP`):

| Camada | Pasta | ID | Conteúdo |
| --- | --- | --- | --- |
| raiz | ECONOMIA-CRIATIVA-SP | `1fVJKl_i4E-yzOcNc_V_9fj0neK3vHbdf` | — |
| bronze | 01_bronze | `1nKr1as6us335UHZ2q5jLmFnQve2JV6mU` | arquivos como baixados (PNAD zip, RAIS parquet, CNPJ, PDFs de método) |
| prata | 02_prata | `1tgkUTTEOZg30Nm5fbk5eqPbshKexDpH1` | recortes harmonizados, deflacionados, com testes |
| ouro | 03_ouro | `1yT2OKBKNZ-ZA2X-ODOFXNf3ll9NMhPRp` | indicadores por segmento e ano (o que vai para o texto) |
| textos | 04_textos | `19k8oDeFnvrt15Pe0peT8CAFKA0MhUC3W` | versões .docx/.pdf do TD e posts |

No Colab: `DATA = '/content/drive/MyDrive/2_PESQUISA/02_PROJETOS-PESQUISA-MODELAGEM/ECONOMIA-CRIATIVA-SP'`
(ajustar se 2_PESQUISA estiver em outro nível do Meu Drive).

## Fontes

| Base | Órgão | Acesso | Sprint |
| --- | --- | --- | --- |
| SIIC 2011-2022, Notas técnicas (Quadro 1: 72 classes CNAE) | IBGE | biblioteca.ibge.gov.br, liv102053 | 0 |
| PNAD Contínua anual, 1ª visita, 2016-2025 | IBGE | ftp.ibge.gov.br | 1 |
| RAIS Vínculos/Estabelecimentos 2015-2025 | MTE | Base dos Dados (BigQuery) ou PDET | 2 |
| CNPJ (dados abertos) | RFB | Base dos Dados `br_rf_cnpj` (BigQuery) | 3 |
| Censo 2022, amostra (Sidra 10262) | IBGE | API servicodados.ibge.gov.br | 3 |
| CEMPRE, PIB dos Municípios | IBGE | API servicodados.ibge.gov.br | 3 |
| Relatório Simplificado de Arrecadação (renúncia de ISS) | SF/PMSP | publicação oficial | 4 |

Versão pública dos agregados (ouro) vai para o Zenodo com DOI ao fim do Sprint 5.
