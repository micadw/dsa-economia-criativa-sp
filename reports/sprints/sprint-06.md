# Onde fica a cultura na cidade: um mapa de 115 mil endereços

*Sprint 6 do estudo sobre a economia criativa de São Paulo: os estabelecimentos culturais e criativos por distrito e subprefeitura, de 2010 a 2025.*

---

Até aqui, o estudo olhou para a cidade como um bloco. Mas São Paulo tem 96 distritos e
32 subprefeituras, e a cultura não se distribui por igual. Este sprint põe o setor no
mapa e cria a base territorial do painel e da análise de políticas que vêm a seguir.

## Como fiz

A fonte é o cadastro de CNPJ da Receita Federal, no retrato de maio de 2026, tratado
pela Base dos Dados. Cada estabelecimento tem um CEP. Liguei cada CEP ao seu ponto
central e esse ponto ao setor censitário do Censo 2022 onde ele cai. O setor diz o
distrito. A tabela oficial da Prefeitura (SMUL) diz a subprefeitura de cada distrito.

O recorte é o mesmo de antes: a tabela-mestra v1, com 71 classes de atividade,
separadas em núcleo, criativa e ampliada. Os microempreendedores individuais (MEI)
entram, mas só em totais por área. Nenhum ponto individual é publicado. Células com
1 a 4 estabelecimentos aparecem em branco nos arquivos públicos.

A cobertura é boa. Ficaram com distrito 94% dos estabelecimentos do núcleo e 93% do
total da cidade. O restante tem CEP sem coordenada e aparece numa linha à parte.

## O que o mapa mostra

São **115 mil estabelecimentos ativos no núcleo cultural**. Eles se concentram no
centro expandido. Os dez distritos com mais estabelecimentos guardam 31% do núcleo e
só 8% da população.

![Núcleo por mil habitantes](../figures/cnpj_nucleo_por_mil_hab_distrito.png)

A diferença entre as pontas é grande. Pinheiros tem 72 estabelecimentos do núcleo por
mil habitantes. Jardim Ângela tem 2. Por subprefeitura, Pinheiros tem 21 vezes a
densidade de Parelheiros.

Perdizes, Alto de Pinheiros e Santa Cecília têm a maior especialização relativa. Nelas,
o núcleo pesa de duas vezes e meia a três vezes mais no total de empresas do que na
média da cidade.

A forma de trabalhar também muda com o território. Nas regiões Leste, Norte e Sul, mais
da metade dos estabelecimentos do núcleo são MEI (mediana de 54% por distrito). No
Centro e no Oeste, são 37%. Na periferia, cultura formalizada é sobretudo
microempreendedor.

## A série histórica

Reconstruí as aberturas de cada ano a partir da data de início de atividade. Também
calculei quantos estavam ativos no fim de cada ano, usando a data de baixa.

![Aberturas por grau](../figures/cnpj_aberturas_grau_2010_2025.png)

As aberturas no núcleo passaram de 4,3 mil em 2010 para 18,7 mil em 2025. O estoque
ativo foi de 32 mil para 118 mil. Houve uma queda em 2020, na pandemia, e um salto em
2021. O crescimento acompanha a expansão do MEI no período.

## Limites

Três cuidados valem para tudo o que vier daqui.

- **Endereço de hoje.** O cadastro guarda só o endereço atual. Uma empresa que mudou
  de distrito aparece no novo endereço em toda a série.
- **Sobrevivência.** Empresas baixadas antes de 2026 entram na série até a data de
  baixa. Mas baixas em lote feitas pela Receita (como a queda de 2018) podem registrar num só
  ano fechamentos que ocorreram antes.
- **Sede não é atividade.** Muitos MEI registram o endereço de casa. O mapa mostra onde
  os empreendedores moram tanto quanto onde trabalham.

## Próximos passos

Com a base territorial pronta, o próximo sprint monta o painel interativo. Ele terá
abas por fonte, mapas por distrito e subprefeitura, séries históricas e download dos
dados. Depois vêm o inventário de políticas culturais municipais e a análise de
associação.

**Arquivos deste sprint:** `src/territorio.py` (consulta), `src/territorio_ouro.py`
(camada ouro), `ref/distrito_subprefeitura.csv` (de-para oficial SMUL) e os CSV
`cnpj_distrito_202605`, `cnpj_subprefeitura_202605` e `cnpj_serie_*_2010_2025` no Drive.

---

*Projeto pessoal com dados abertos; não representa posição oficial da PMSP.*
