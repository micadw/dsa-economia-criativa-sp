# CLAUDE.md — dsa-economia-criativa-sp

## Contexto
Estudo independente de Mica (Amilcar Ferraz Farina) sobre a economia cultural e
criativa da cidade de São Paulo, em tripé de dados oficiais: RAIS (trabalho formal),
PNAD Contínua + CNPJ/MEI (trabalho total) e CEMPRE/PIB/renúncia pública (empresas e valor).
Trabalha em sprints; cada sprint termina com um relatório curto em `reports/sprints/`
no formato de post (como o post do TD nº 0 "Que problema é este?").

## Regras
- Só dados públicos. Nunca usar informação obtida no cargo na PMSP.
- ISS por código de serviço tem sigilo fiscal: não entra aqui, nem no Drive pessoal,
  nem no GitHub. Aqui só entra a renúncia de ISS já publicada no Relatório
  Simplificado de Arrecadação.
- Toda saída pública leva o aviso institucional do README.
- Dados brutos no Drive `ECONOMIA-CRIATIVA-SP/01_bronze`; nunca no git.
- `ref/tabela_mestra_*.csv` é a única fonte de recorte. Mudança de recorte = nova
  versão da tabela + nota no relatório do sprint.
- Commits em Conventional Commits em português (`feat(pnad): ...`).
- Célula repetida entre notebooks vira função em `src/`.
- Estimativas da PNAD saem com IC; CV > 15% → agregar por área ou acumular anos.
- Referências do quinquênio recente (2021+); clássicas só acompanhadas de atualização.
- Português do Brasil; textos curtos, frases < 25 palavras.

## Códigos úteis
- Município de São Paulo: IBGE 3550308 (RAIS usa 355030); UF 35.
- PNAD Contínua: capital = variável `Capital` == 35.
