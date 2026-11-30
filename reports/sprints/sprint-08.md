# O que a Prefeitura põe no território: um inventário das políticas culturais

*Sprint 8 do estudo sobre a economia criativa de São Paulo: as políticas culturais e correlatas de várias secretarias, distrito por distrito, só com dados públicos.*

---

A pergunta deste trecho do estudo é direta: quais políticas municipais estão associadas
ao núcleo cultural e às demais partes do setor? Antes de medir qualquer associação, é
preciso saber o que existe e onde. Este sprint monta esse inventário.

## O que entrou

Tudo vem do portal de dados abertos da Prefeitura e do GeoSampa. Cada item foi ligado
ao distrito onde fica.

| Política | Secretaria | Itens |
|---|---|---|
| Equipamentos culturais municipais (bibliotecas, casas de cultura, teatros, salas do Circuito Spcine, museus, estúdios criativos) | SMC | 221 |
| CEUs | SME | 59 |
| Fab Labs | SMIT | 14 |
| Telecentros | SMIT | 138 |
| Atendimento ao empreendedor e Teias (coworking público) | SMDET/Adesampa | 65 |
| Atrativos turísticos | SMTUR | 121 |
| Equipamentos culturais estaduais, federais e privados | outras esferas | 327 |
| Bens tombados (lotes) | SMC/DPH | 6.343 |
| Projetos do Fomento à Cultura da Periferia, 2016–2023 (com distrito) e 2025 (com área) | SMC | 278 + 30 |

Há ainda uma peça especial: as **quatro áreas da Lei de Fomento à Cultura da
Periferia** (Lei 16.496/2016). A lei classifica os 96 distritos pela renda dos
domicílios no Censo 2010. A Área 3, a periferia mais pobre, recebe a maior parte dos
recursos do programa. Essa regra objetiva ajuda a comparar territórios na análise.

## Um primeiro olhar

![Participação por área da Lei de Fomento](../figures/politicas_areas_fomento.png)

O retrato tem três traços.

**A rede da SMC é mais densa onde há menos gente.** A Área 1, a menos vulnerável,
tem 17% da população e 38% dos equipamentos da SMC. A periferia (Área 3) tem 51% da
população e 32% dos equipamentos. São quase 4 equipamentos por 100 mil habitantes na
Área 1 e 1 na Área 3.

**Na periferia, o equipamento é o CEU.** Dois terços dos CEUs estão na Área 3. Eles
somam educação, esporte e cultura, e mudam o desenho da oferta pública nesses bairros.

**As empresas culturais crescem mais onde há menos delas.** A Área 3 tem só 19% das
empresas do núcleo. Mas foi onde o número mais cresceu entre 2015 e 2025: mediana de
+174% por distrito, contra +77% na Área 1. Na periferia, a mediana de MEI entre elas é de 62% por distrito.

E uma associação fraca: distritos com mais equipamentos da SMC por habitante não têm
muito mais empresas culturais (correlação de 0,18, não significativa). Os equipamentos
de outras esferas, concentrados no centro expandido, acompanham bem mais as empresas
(0,56). Isso é **associação**, não efeito. O centro reúne tudo ao mesmo tempo.

## O Fomento à Periferia no mapa

O programa publica uma planilha de transparência com os 278 projetos selecionados de
2016 a 2023. Cada linha traz o distrito, o valor e a linguagem. A lista da 10ª edição
(2025) traz a área e a macrorregião.

A lei se cumpre na prática. Entre 2016 e 2023, **74% dos projetos e R$ 65 milhões**
foram para a Área 3. A Área 2 ficou com 21%. Oito em cada dez distritos da periferia
tiveram ao menos um projeto. Na 10ª edição, 22 dos 30 selecionados são da Área 3.

E a associação com as empresas? Dentro da Área 3, distritos com mais projetos por
habitante não tiveram crescimento maior de empresas culturais (correlação perto de
zero). O programa apoia coletivos, não empresas. Seu efeito, se houver, deve aparecer
em outros lugares: público, ocupação de espaços, renda de quem trabalha com cultura.

## O que ainda falta

- **VAI e outros editais da SMC:** os resultados saem no Diário Oficial em listas por
  proponente, sem distrito. Ficam para uma próxima rodada.
- **Virada Cultural e carnaval de rua:** sem base com locais e anos.
- **PROMAC e orçamento por território:** a execução da SOF não é regionalizada para a
  cultura.

**Cuidados com dados pessoais.** As listas oficiais trazem nomes de proponentes. Nada
disso entra no estudo: as tabelas guardam só contagens e valores por distrito e ano.

## Próximo passo

O Sprint 9 faz a análise de associação de verdade. Vai comparar distritos parecidos
em população e renda e usar o ano de inauguração dos equipamentos (quase todos o têm)
para um antes e depois. A pergunta é se a abertura de empresas culturais muda depois
que um equipamento chega ao distrito.

**Arquivos deste sprint:** `src/politicas.py` e `src/editais.py`; tabelas `politicas_*` e
`editais_fcp_*` no painel e no Drive.

---

*Projeto pessoal com dados abertos; não representa posição oficial da PMSP.*
