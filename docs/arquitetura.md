# Arquitetura

Cada ferramenta tem um papel só. O GitHub é a versão oficial do código e dos textos;
o Drive guarda os dados; o Colab é onde o código pesado roda; o Claude orquestra,
escreve e revisa; Zenodo e Substack são as saídas públicas.

```
                ┌──────────────────────────── estudo (este repo) ─────────────────────────────┐
 fontes públicas│                                                                             │
 IBGE · MTE ·   │  Drive 01_bronze ──► Colab/Claude (src/, notebooks/) ──► Drive 02_prata    │
 RFB · PMSP     │                                                    │                        │
 (publicadas)   │                                                    ▼                        │
                │  GitHub micadw/dsa-economia-criativa-sp ◄── Drive 03_ouro (agregados)      │
                │        │  ref/ · src/ · notebooks/ · reports/sprints/ · paper/              │
                │        ▼                                                                    │
                │  Zenodo (TD + agregados, DOI)  ──►  Substack (post por sprint e do TD)     │
                └─────────────────────────────────────────────────────────────────────────────┘

```

## Papéis

| Componente | Onde | Papel |
| --- | --- | --- |
| Drive | `2_PESQUISA/02_PROJETOS-PESQUISA-MODELAGEM/ECONOMIA-CRIATIVA-SP` | dados bronze/prata/ouro e versões de texto |
| GitHub | `micadw/dsa-economia-criativa-sp` (privado) | código, tabela-mestra, relatórios, manuscrito |
| Colab | notebooks abertos do GitHub | RAIS via BigQuery (exige projeto GCP do usuário), rodadas pesadas |
| Claude (sessão na nuvem) | este ambiente | coleta IBGE (FTP e API), recortes, relatórios, revisão; PNAD roda aqui |
| Zenodo | conta do autor | DOI do TD e dos agregados |
| Substack | publicação só na web | posts de sprint e do TD |

## Só dados públicos

A pesquisa só usa o que qualquer pessoa consegue baixar. O ISS por código de serviço
tem sigilo fiscal e não entra no estudo. A tabela-mestra é pública e pode ser reusada
por outros estudos.
