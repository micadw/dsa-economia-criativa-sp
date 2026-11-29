# Um em cada dez, e quatro em cada dez por conta própria

*Sprint 1 do estudo sobre a economia criativa de São Paulo: o que a PNAD Contínua mostra sobre quem trabalha na cultura na capital.*

---

Quantas pessoas trabalham na cultura em São Paulo? A pergunta parece simples, mas a
resposta depende de onde se olha. Os registros de emprego formal só enxergam quem tem
carteira assinada. Na cultura, muita gente trabalha de outro jeito: por projeto, por
cachê, como microempreendedor.

Para ver essa parte, este sprint usou a PNAD Contínua, a pesquisa domiciliar do IBGE.
Ela pergunta às pessoas o que fazem e onde trabalham, tenham carteira ou não. Apliquei
o mesmo recorte que o IBGE usa nos seus indicadores culturais: 21 atividades
econômicas e 50 ocupações. Entra quem trabalha numa atividade cultural ou exerce uma
ocupação cultural.

O primeiro teste foi reproduzir o número oficial. O IBGE publicou que 10,1% dos
ocupados da capital estavam no setor cultural em 2024. A conta deste estudo deu 10,06%.
O recorte está certo.

## Estável há uma década

Entre 2016 e 2025, a cultura reuniu de 9% a 12% dos ocupados da cidade, algo entre 530
mil e 740 mil pessoas. As oscilações de um ano para outro ficam dentro da margem de erro
da pesquisa. Não há sinal de crescimento nem de queda.

![Ocupados no setor cultural na capital](../figures/pnad_pct_cultura_capital.png)

## A diferença não é a informalidade

Esperava encontrar um setor muito mais informal que o resto da economia. Não é o que os
dados mostram. Na média de 2022 a 2025, 34% dos ocupados da cultura na capital eram
informais, contra 31% no total: uma diferença pequena, de cerca de 3 pontos.

A diferença grande está em outro lugar. **41% trabalham por conta própria**, contra 26%
no conjunto dos ocupados. São 15 pontos a mais. Boa parte dessas pessoas tem CNPJ, o que
as tira da conta da informalidade, mas também da RAIS, que só registra empregados.

Outro dado ajuda a entender o setor: metade dos ocupados da cultura exerce uma ocupação
cultural fora de empresas culturais. É o designer na indústria, o fotógrafo no comércio,
o músico contratado por um hotel. Um recorte só por atividade da empresa perderia essas
pessoas.

O rendimento mediano é mais alto na cultura, cerca de R$ 3.560 por mês contra R$ 2.780
no total, em reais de 2025. Isso reflete a composição do recorte, que inclui arquitetos,
publicitários e desenvolvedores web, e não deve ser lido como "a cultura paga bem".

## O que isso muda no estudo

O resultado reforça o desenho em três pilares. Se 41% trabalham por conta própria, a RAIS
sozinha conta pouco mais da metade do setor. O cadastro de empresas, com os MEI, deixa de
ser complemento e vira peça central.

## O que vem a seguir

O próximo sprint usa a RAIS para medir o emprego formal e a massa salarial da cultura na
capital, de 2015 a 2025. A pergunta de partida: quanto da folha formal da cidade passa
pelo setor?

---

*Este texto expressa opinião pessoal e usa apenas publicações e dados públicos. Não
representa a Prefeitura de São Paulo nem qualquer de seus órgãos. Licença CC BY 4.0.*

## Ficha técnica

| Indicador (capital, média 2022-2025) | Cultura | Total | Diferença (IC 95%) |
| --- | --- | --- | --- |
| Informais (%) | 34,3 | 31,1 | +3,2 (+0,5 a +6,0) |
| Conta própria (%) | 41,4 | 26,0 | +15,4 (+12,5 a +18,4) |
| Contribuem para a previdência (%) | 67,2 | 71,7 | −4,5 (−7,4 a −1,5) |
| Rendimento mediano real, trabalho principal (R$ de 2025) | 3.563 | 2.778 | +785 (+423 a +1.147) |

- **Dados:** PNAD Contínua anual, 1ª visita, 2016-2019 e 2022-2025 (2020-2021 sem 1ª visita).
  Capital = variável `Capital` 35. Amostra de ocupados na cultura: 323 a 447 pessoas por ano.
- **Recorte:** SIIC/IBGE, 21 classes CNAE-Domiciliar e 50 ocupações COD
  (`ref/pnad_recorte_siic.csv`).
- **Informalidade:** definição do IBGE (sem carteira no setor privado e no doméstico;
  empregador e conta própria sem CNPJ; auxiliar familiar).
- **Erros-padrão:** 200 pesos replicados do IBGE. CV da participação: 5,6% a 8,1%.
- **Deflação:** IPCA, média anual (2025: meses disponíveis na API do IBGE).
- **Limites:** a PNAD registra onde a pessoa mora, não onde trabalha; o recorte SIIC inclui
  atividades periféricas (telecomunicações, comércio de equipamentos); rendimento por ano
  isolado tem CV de até 17% e só é reportado na média de 4 anos.
- **Reprodução:** `src/pnad.py`, `src/pnad_serie.py`, notebook `002_pnad_capital`.
