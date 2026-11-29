# Onde estão os informais da cultura

> **Nota de revisão (29/11/2026):** os números deste relatório usam a tabela-mestra v0 (72 classes). Na v1 a classe 73.19-0 (promoção de vendas e marketing direto) saiu do recorte; ver `docs/decisoes.md`. Os números atualizados estão no texto para discussão (`paper/`) e nos arquivos `*_v1.csv`.

*Sprint 3 do estudo sobre a economia criativa de São Paulo: o Censo 2022 e o cadastro de CNPJ mostram a parte do setor que a RAIS não vê.*

---

Os dois sprints anteriores deixaram uma pergunta. A PNAD mostrou que quatro em cada dez
trabalhadores da cultura atuam por conta própria. A RAIS mostrou que o núcleo cultural
quase não cresce no emprego com carteira. Onde está, então, esse trabalho?

Este sprint usou duas bases públicas para responder: o Censo Demográfico 2022, que
pergunta a todos os moradores como trabalham, e o cadastro de CNPJ da Receita Federal,
que registra as empresas e os microempreendedores individuais (MEI).

## O Censo confirma: o núcleo é informal

O Censo publica, para cada município, os ocupados por seção de atividade e por posição
na ocupação. A seção "Artes, cultura, esporte e recreação" é o retrato mais próximo do
núcleo cultural que ele oferece. Em São Paulo, ela reunia 94 mil pessoas em 2022.

Nessa seção, **46% eram informais**, contra 30% no total da cidade. Quase metade
trabalhava por conta própria, e um em cada quatro fazia isso sem CNPJ. Na seção de
informação e comunicação, que inclui software e mídia, a informalidade era de apenas 17%.

![Informalidade por seção](../figures/censo_informalidade_secoes.png)

Isso explica um resultado do Sprint 1. Na média do setor amplo, a informalidade da
cultura parecia só um pouco maior que a da cidade (34% contra 31%). É que o setor amplo
mistura duas realidades: um núcleo muito informal e uma ponta de tecnologia muito formal.

## O CNPJ mostra a parte que se formalizou

Em maio de 2026, a capital tinha 122 mil estabelecimentos ativos nas atividades do
núcleo cultural. **41% eram MEI.** Na área que a Firjan chama de "Cultura" (artes
cênicas, música, patrimônio, expressões culturais), mais da metade eram MEI.

A comparação com a RAIS dá a medida do que ela não vê. O mesmo núcleo que tem 122 mil
CNPJs ativos soma só 41 mil empregos com carteira. A maior parte dessas empresas não tem
nenhum empregado: é uma pessoa trabalhando sozinha.

## O que isso muda no estudo

O núcleo cultural de São Paulo é, em boa medida, feito de gente que trabalha por conta
própria: metade sem CNPJ, metade como MEI. Qualquer política para o setor que se apoie
só no emprego formal vai olhar para a menor parte dele.

## O que vem a seguir

O próximo sprint cruza as quatro bases (PNAD, RAIS, Censo e CNPJ) para estimar o tamanho
do núcleo por todos os lados, e investiga as diferenças que não fecham.

---

*Este texto expressa opinião pessoal e usa apenas publicações e dados públicos. Não
representa a Prefeitura de São Paulo nem qualquer de seus órgãos. Licença CC BY 4.0.*

## Ficha técnica

| Censo 2022, capital (Sidra 10262) | Ocupados | Informais (%) | Conta própria (%) | Conta própria sem CNPJ (%) |
| --- | --- | --- | --- | --- |
| Artes, cultura, esporte e recreação | 93.824 | 45,7 | 46,6 | 26,4 |
| Informação e comunicação | 228.717 | 16,6 | 19,1 | 5,9 |
| Atividades profissionais, científicas e técnicas | 387.582 | 27,0 | 30,5 | 12,3 |
| Total da cidade | 5.590.930 | 29,5 | 24,6 | 15,5 |

| CNPJ, capital, maio/2026 | Estabelecimentos ativos | MEI ativos | % MEI |
| --- | --- | --- | --- |
| Núcleo cultural | 121.915 | 50.459 | 41,4 |
| Indústria criativa | 186.217 | 63.899 | 34,3 |
| Economia criativa ampliada | 50.032 | 15.484 | 30,9 |
| Área Firjan "Cultura" | 42.188 | 22.685 | 53,8 |
| Seção R (CNAE 90 a 93) | 38.863 | 14.361 | 37,0 |
| Total da cidade | 2.730.847 | 970.159 | 35,5 |

- **Censo:** amostra do Censo Demográfico 2022, tabela Sidra 10262 (nível município), via
  `src/censo.py`. Informais pela definição do IBGE. A seção R inclui esporte, recreação e
  jogos, não só cultura. Os microdados públicos do Censo não têm município nem ocupação
  detalhada; o recorte completo do SIIC exigiria o **acesso controlado** do IBGE
  (cadastro e termo de compromisso, até área de ponderação).
- **CNPJ:** `basedosdados.br_rf_cnpj` (endereço novo; o antigo `br_me_cnpj` foi
  descontinuado), retrato de 2026-05-01, o mais recente no nível gratuito. Estabelecimentos
  com situação cadastral ativa e atividade principal no recorte; MEI ativo pela opção e
  datas do Simples. Consulta em `src/cnpj.py::sql_mei`. Não havia retrato de 2022 no nível
  gratuito para comparar com o Censo.
- **Cuidados:** CNPJ ativo não é empresa em operação (há registros inativos de fato); um MEI
  pode ter atividade principal declarada diferente da que exerce; o Censo é de 2022 e o CNPJ, de 2026.
- **Pendente para o Sprint 4:** CEMPRE e PIB municipal (denominadores), triangulação.
