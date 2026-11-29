# O emprego formal cresce, mas puxado pela tecnologia

> **Nota de revisão (29/11/2026):** os números deste relatório usam a tabela-mestra v0 (72 classes). Na v1 a classe 73.19-0 (promoção de vendas e marketing direto) saiu do recorte; ver `docs/decisoes.md`. Os números atualizados estão no texto para discussão (`paper/`) e nos arquivos `*_v1.csv`.

*Sprint 2 do estudo sobre a economia criativa de São Paulo: o que a RAIS mostra sobre o trabalho com carteira na capital.*

---

O sprint anterior mostrou que quatro em cada dez pessoas que trabalham na cultura em
São Paulo o fazem por conta própria. Este sprint olhou para o outro lado: o emprego
formal, registrado na RAIS, o cadastro anual que todo empregador entrega ao governo.

Usei as mesmas 72 atividades econômicas que o IBGE considera culturais. A pergunta foi
simples: quantos vínculos com carteira essas atividades somam na capital, e quanto da
folha de salários da cidade passa por elas?

## Um em cada dezesseis empregos, um em cada nove reais

Em 2025, as atividades culturais e criativas somavam **343 mil vínculos formais** na
cidade, 6,2% do emprego com carteira. Na folha de pagamento, o peso é maior: **11%** da
massa salarial de dezembro. O salário médio do setor é 1,8 vez a média da cidade.

O número é próximo do que o estudo do Rio encontrou para lá (10,7% da massa salarial).
Os recortes não são idênticos, mas a ordem de grandeza bate.

## Quem cresceu

Em dez anos, o emprego formal do setor cresceu 20%, contra 8% do total da cidade. Quase
todo esse crescimento veio da tecnologia: desenvolvimento de software e serviços de
informação passaram de 70 mil para 131 mil vínculos.

![Emprego formal por área](../figures/rais_vinculos_area_capital.png)

O núcleo cultural, que reúne artes cênicas, música, cinema, edição, museus e
arquitetura, ficou praticamente parado: cerca de 35 mil vínculos em 2015 e 41 mil em
2025, sempre perto de 0,7% do emprego formal. As mídias tradicionais, como rádio, TV e
editoras, encolheram de 58 mil para 47 mil.

## O que isso muda no estudo

Dizer que "a economia criativa cresce" esconde duas histórias. Uma é a da tecnologia,
que cresce com carteira assinada e salário alto. A outra é a do núcleo cultural, que
pouco aparece na RAIS porque trabalha, em grande parte, por conta própria. A PNAD já
tinha sugerido isso; a RAIS confirma pelo outro lado.

Por isso o estudo vai apresentar sempre os dois recortes: o setor amplo e o núcleo.

## O que vem a seguir

O próximo sprint conta as empresas, incluindo os microempreendedores individuais, que
não aparecem na RAIS. É ali que deve estar boa parte do núcleo cultural.

---

*Este texto expressa opinião pessoal e usa apenas publicações e dados públicos. Não
representa a Prefeitura de São Paulo nem qualquer de seus órgãos. Licença CC BY 4.0.*

## Ficha técnica

| Indicador (capital) | 2015 | 2019 | 2022 | 2025 |
| --- | --- | --- | --- | --- |
| Vínculos formais, total da cidade (mil) | 5.126 | 4.982 | 5.390 | 5.516 |
| Vínculos nas 72 classes SIIC (mil) | 287 | 278 | 328 | 343 |
| % dos vínculos | 5,6 | 5,6 | 6,1 | 6,2 |
| % da massa salarial de dezembro | 7,7 | 8,2 | 9,6 | 11,0 |
| Núcleo: % dos vínculos | 0,70 | 0,68 | 0,70 | 0,75 |
| Núcleo: % da massa | 1,05 | 0,94 | 0,92 | 1,00 |
| Remuneração média do setor / média da cidade | 1,38 | 1,47 | 1,57 | 1,77 |

- **Dados:** RAIS Vínculos (MTE), tabela `basedosdados.br_me_rais.microdados_vinculos`, 2015-2025;
  vínculos ativos em 31/12 no município 3550308. Consulta no BigQuery (sandbox, 3,4 GB processados),
  gerada por `src/rais.py::sql_agregado`.
- **Recorte:** `ref/tabela_mestra_v0.csv` (72 classes SIIC; graus e áreas Firjan em status *proposta*).
  A área "Tecnologia" cobre só as classes de TI que o SIIC inclui.
- **Massa salarial:** soma da remuneração de dezembro, em valores nominais; as participações não dependem de deflação.
- **Pontos a checar no Sprint 4:** salto de 14 mil vínculos em "Consumo" entre 2021 e 2022
  (possível reclassificação ou efeito da transição para o eSocial); efeito sede (vínculo
  registrado no endereço do estabelecimento declarante).
- **Arquivos:** `03_ouro/rais_capital_agregado_2015_2025.csv` e
  `rais_capital_indicadores_2015_2025.csv`; a base por classe CNAE (7.080 linhas) está
  no Drive da conta micadatawise (`bq-results-20261129-100406-*.csv`).
