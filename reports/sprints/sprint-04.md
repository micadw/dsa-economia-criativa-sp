# Quanto pesa, afinal: cerca de 10% do PIB, e 1% no núcleo

> **Nota de revisão (29/11/2026):** os números deste relatório usam a tabela-mestra v0 (72 classes). Na v1 a classe 73.19-0 (promoção de vendas e marketing direto) saiu do recorte; ver `docs/decisoes.md`. Os números atualizados estão no texto para discussão (`paper/`) e nos arquivos `*_v1.csv`.

*Sprint 4 do estudo sobre a economia criativa de São Paulo: as quatro bases cruzadas e uma estimativa do peso do setor no PIB da cidade.*

---

Depois de três sprints olhando o setor por ângulos diferentes, faltava a pergunta que
todo mundo faz primeiro: quanto a economia criativa pesa no PIB de São Paulo?

Não existe um número oficial pronto. O IBGE calcula o PIB de cada município, mas só o
divide em quatro grandes setores: agropecuária, indústria, serviços e administração
pública. A cultura não aparece separada. Para chegar a ela, é preciso estimar.

## Como estimei

A ideia é simples. Se o setor paga uma certa fatia dos salários da cidade, ele deve gerar
uma fatia parecida do valor que a cidade produz. Calculei essa fatia de três jeitos:

- pela **RAIS**, a folha de pagamento dos empregos formais;
- pelo **Cadastro Central de Empresas (CEMPRE)** do IBGE, que mede salários por atividade econômica, de forma independente;
- pela **PNAD Contínua**, que soma a renda de todos os trabalhadores, inclusive informais e autônomos.

As duas primeiras dão quase o mesmo número: as atividades culturais e criativas pagam
cerca de 10% dos salários formais da cidade. Duas fontes independentes que concordam
dão confiança ao resultado.

## O resultado

Em 2023, o setor cultural e criativo amplo respondeu por cerca de **10% do PIB da
cidade**, algo como **R$ 110 bilhões**. Somando a renda dos informais e de quem exerce
ocupações culturais fora do setor, a estimativa sobe para cerca de 12%, com margem de
9% a 16%.

![PIB estimado](../figures/pib_estimado_2023.png)

Esse número esconde grandes diferenças. Mais da metade dele vem da **tecnologia**
(software e serviços de informação). O **núcleo cultural** (artes cênicas, música,
cinema, edição, museus, arquitetura, publicidade) responde por cerca de **1% do PIB,
perto de R$ 10 bilhões**. A área que a Firjan chama de "Cultura" fica em 0,2%.

O recorte mais próximo do usado no estudo do Rio, sem as atividades de apoio, dá 8% do
PIB. O Rio encontrou 8% para a capital fluminense. As contas não são idênticas, mas a
ordem de grandeza é a mesma.

## Por que tratar como estimativa

O método supõe que o setor transforma salários em valor adicionado na mesma proporção
que o resto da economia. Isso tende a inflar setores de salário alto, como tecnologia,
e a subestimar setores com muito trabalho autônomo, como o núcleo cultural. Por isso
apresento faixas e mais de uma fonte, não um número único.

## O que mais o cruzamento mostrou

- **RAIS e CEMPRE batem.** Em 2022, a RAIS registrava 328 mil vínculos nas atividades
  do setor; o CEMPRE, 326 mil assalariados.
- **O núcleo vai além do emprego.** O CEMPRE conta 97 mil pessoas ocupadas no núcleo,
  das quais só 37 mil são assalariadas. O resto são sócios e proprietários. Com o MEI e
  os informais, isso confirma que o núcleo é feito sobretudo de gente trabalhando por
  conta própria.
- **O salto de 2022 na RAIS tem nome.** Os 14 mil vínculos a mais na área de Consumo
  vieram quase todos de uma classe: "atividades de publicidade não especificadas"
  (promoção de vendas, marketing direto), que passou de 18 mil para 29 mil vínculos. Não
  é crescimento da cultura; é provavelmente a entrada de grandes empregadores de
  promoção de vendas nessa classe.

## O que vem a seguir

O último sprint junta tudo num texto para discussão, com método, limites e referências,
e prepara a versão para o Zenodo e o post aqui.

---

*Este texto expressa opinião pessoal e usa apenas publicações e dados públicos. Não
representa a Prefeitura de São Paulo nem qualquer de seus órgãos. Licença CC BY 4.0.*

## Ficha técnica

**Participação estimada no PIB municipal (PIB 2023: R$ 1.066,8 bi)**

| Recorte | Fonte da participação | 2022 | 2023 | R$ bi (2023) |
| --- | --- | --- | --- | --- |
| Setor amplo (72 classes SIIC) | CEMPRE | 9,7% | 10,4% | 111 |
| Setor amplo (72 classes SIIC) | RAIS | 9,6% | 10,3% | 110 |
| Núcleo + indústria criativa | CEMPRE | 7,6% | 8,1% | 86 |
| Núcleo + indústria criativa | RAIS | 7,2% | 7,8% | 84 |
| Núcleo cultural | CEMPRE | 0,86% | 0,92% | 10 |
| Núcleo cultural | RAIS | 0,93% | 0,99% | 11 |
| Área Tecnologia | CEMPRE | 5,2% | 5,6% | 60 |
| Área Mídias | CEMPRE | 1,2% | 1,2% | 13 |
| Área Consumo | CEMPRE | 1,0% | 1,1% | 11 |
| Área "Cultura" | CEMPRE | 0,17% | 0,20% | 2 |
| Amplo + ocupações culturais, com informais | PNAD (renda do trabalho) | 14,3% (IC 9,9 a 18,7) | 12,4% (IC 9,2 a 15,7) | 133 (98 a 167) |

**Triangulação do emprego (2022)**

| Medida | Setor amplo | Núcleo |
| --- | --- | --- |
| Vínculos formais (RAIS) | 328 mil | 38 mil |
| Assalariados (CEMPRE) | 326 mil | 37 mil |
| Pessoal ocupado, com sócios (CEMPRE) | 504 mil | 97 mil |
| Ocupados, recorte SIIC por atividade ou ocupação (PNAD) | 735 mil (IC 619 a 852 mil) | n.d. |
| Ocupados, seção "Artes, cultura, esporte e recreação" (Censo) | n.d. | 94 mil |
| Estabelecimentos ativos (CNPJ, maio/2026) | 358 mil | 122 mil |

- **PIB:** IBGE, PIB dos Municípios, tabela Sidra 5938, 2015-2023. A abertura do valor
  adicionado por setor só está disponível até 2021; a estimativa usa o PIB total.
- **CEMPRE:** tabela Sidra 9528 (unidades locais por classe CNAE, município), 2022-2024;
  71 das 72 classes encontradas; 2 classes com sigilo por ano. `src/contas.py`.
- **Método:** participação na massa de salários (ou na renda do trabalho, na PNAD) ×
  PIB municipal. Hipótese de razão salário/valor adicionado igual à média da cidade.
  Como referência, a Firjan estimou a indústria criativa em 3,59% do PIB nacional e 5,3%
  do PIB do estado de São Paulo em 2023; a capital concentra o setor, e os recortes
  diferem.
- **Salto de 2022 (RAIS):** classe 73.19-0, de 17.572 vínculos (2021) para 28.552 (2022)
  e 30.339 (2023). A classe entra na área Consumo pela proposta da tabela-mestra;
  avaliar se deve sair do núcleo/criativa na versão 1 da tabela.
- **Arquivos:** `03_ouro/pib_cultural_criativo_estimado_2022_2023.csv`,
  `cempre_capital_grupos_2022_2024.csv`, `pib_capital_2015_2023.csv`,
  `pnad_participacao_renda_trabalho_2022_2025.csv`.
