# Plano de sprints

Seis sprints curtos, de 28/11 a 16/12/2026. Cada um termina com: código no repo,
dados no Drive e um relatório em `reports/sprints/sprint-NN.md`, no formato de post
(título, linha fina, 4-6 parágrafos, "o que vem a seguir", aviso institucional).

| Sprint | Datas | Entrega | Onde roda | Teste de aceite |
| --- | --- | --- | --- | --- |
| 0. Estrutura | 28/11 | Drive, repo, arquitetura, tabela-mestra v0 (72 classes SIIC) | Claude | tabela com 72 classes; repo e Drive criados |
| 1. PNAD Contínua ✔ | 28/11 | ocupados culturais na capital, informalidade, conta própria, rendimento, 2016-2025 | Claude | reproduzir os 10,1% do SIIC para SP em 2024 (± IC) |
| 2. RAIS ✔ | 29/11 | vínculos, estabelecimentos, massa salarial criativa, 2015-2025 | Colab (BigQuery) | ordem de grandeza compatível com Firjan para o estado |
| 3. Censo 2022, CNPJ/MEI ✔ (CEMPRE e PIB → Sprint 4) | 29/11 | empresas e MEI ativos por classe e CEP; CEMPRE; PIB municipal | Claude + Colab | CEMPRE × RAIS na mesma ordem de grandeza |
| 4. Triangulação e PIB estimado ✔ | 29/11 | testes cruzados; renúncia de ISS publicada; nota metodológica | Claude | divergências explicadas por escrito |
| 5. Texto ✔ (v0.9) | 29/11 | TD em IMRaD (~12 p.), post Substack, depósito Zenodo | Claude + revisão | fontes conferidas, números rerodados, aviso institucional |

## Decisões em aberto

1. **Lista de recorte.** Base: as 72 classes do SIIC/IBGE (públicas). A lista CNAE/CBO
   da Firjan não está no relatório; correspondência Firjan fica como "proposta" até
   validar no Painel de Dados ou com a equipe do Mapeamento.
2. **Recorte ocupacional (CBO).** Entra no Sprint 2, se a lista CBO da Firjan for obtida;
   senão, usar a lista de ocupações culturais do SIIC (PNAD/COD).
3. **Nome do Projeto do Claude** para esta pesquisa (sugestão: `2.02 PESQUISA · ECONOMIA-CRIATIVA`).

## Riscos do cronograma

- RAIS 2024-2025 pode ainda não estar na Base dos Dados → usar PDET (download manual no Drive).
- CNPJ completo é grande (~5 GB zipado) → filtrar por UF/município em streaming no Colab.
