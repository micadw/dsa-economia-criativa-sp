# Quando a política chega, as empresas culturais aparecem?

*Sprint 9 do estudo sobre a economia criativa de São Paulo: um antes e depois da chegada de salas de cinema, equipamentos culturais e do Fomento à Periferia aos distritos.*

---

O Sprint 8 mostrou onde estão as políticas e onde estão as empresas culturais. Mas
estar no mesmo lugar não quer dizer que uma puxa a outra. Este sprint faz uma pergunta
mais estreita: **depois que uma política chega a um distrito, as aberturas de empresas
culturais mudam?**

## Como fiz

Usei três chegadas com data conhecida:

- **Salas do Circuito Spcine:** 19 distritos ganharam uma sala em 2016, a maioria em CEUs.
- **Novos equipamentos da SMC:** bibliotecas, casas de cultura, centros culturais,
  teatros, escolas de arte e estúdios criativos inaugurados de 2012 a 2021
  (11 distritos).
- **Fomento à Cultura da Periferia:** o ano do primeiro projeto selecionado no distrito,
  de 2016 a 2021 (46 distritos das Áreas 2 e 3).

O desfecho principal são as aberturas de empresas do núcleo cultural por 10 mil
habitantes, ano a ano, de 2010 a 2025.

O método é o das diferenças em diferenças escalonadas e empilhadas. Para cada ano de
chegada, comparo os distritos que receberam a política com os que nunca a receberam,
quatro anos antes e cinco depois. Esse desenho evita os vieses conhecidos do modelo
simples com efeitos fixos quando a adoção é escalonada (Roth et al., 2023). Uso os
pesos corretivos de Wing, Freedman e Hollingsworth (2024): sem eles, o estimador
empilhado básico pesa de forma diferente as tendências de tratados e controles.

O ponto decisivo é **comparar distritos parecidos**. Por isso, a especificação
principal compara só distritos da mesma área da Lei de Fomento à Periferia, que agrupa
os territórios pela renda.

![Event study](../figures/antes_depois_event_study.png)

## O que encontrei

**Sem esse cuidado, o resultado engana.** Comparando com todos os distritos, as três
políticas parecem associadas a *menos* aberturas no núcleo. Mas o mesmo sinal aparece
nas atividades criativas e na ampliada, que não deveriam reagir a um cinema ou a um
edital. É um efeito de composição: as políticas foram para a periferia, onde a
dinâmica de abertura de empresas é outra.

**Com a comparação justa, nada se move.** Dentro da mesma área de renda, as estimativas
ficam perto de zero nas três políticas:

| Chegada | Mudança nas aberturas do núcleo (por 10 mil hab.) | Intervalo de 95% | Em relação à média anterior |
|---|---|---|---|
| Sala do Circuito Spcine | −0,14 | −0,70 a +0,43 | de −10% a +6% |
| Novo equipamento da SMC | +0,05 | −0,80 a +0,90 | de −13% a +15% |
| 1º projeto do Fomento à Periferia | −0,20 | −0,64 a +0,23 | de −16% a +6% |

A participação do núcleo no total de aberturas também não muda.

**Como ler isso.** Não é prova de que as políticas "não funcionam". Elas não foram
desenhadas para abrir empresas. Um cinema forma público, uma casa de cultura oferece
oficinas, o Fomento sustenta coletivos. O resultado diz algo mais modesto: na escala do
distrito e no prazo de cinco anos, não há sinal de que essas chegadas mudem a abertura
de CNPJs culturais. Os intervalos permitem descartar efeitos grandes, acima de 15%.

## Limites

- **Poucos tratados.** Onze distritos com novo equipamento da SMC é pouco. O intervalo
  é largo.
- **Pré-tendência.** No Spcine, o ano anterior à chegada (2015) ficou acima dos demais.
  O teste conjunto não rejeita tendências paralelas (p = 0,15), mas vale cautela.
- **Escolha dos lugares.** A política não chega ao acaso. Comparar dentro da mesma área
  de renda reduz o problema, mas não o elimina.
- **CNPJ não é tudo.** Coletivos, artistas informais e o público não aparecem no
  cadastro de empresas. Um efeito real pode estar nesses lugares.
- **Endereço atual.** A série usa o endereço das empresas em 2026.

## Próximo passo

O Sprint 10 fecha o ciclo: o texto para discussão nº 2, com os resultados de
território e políticas, e um post para o Substack.

**Arquivos deste sprint:** `src/antes_depois.py`; `antes_depois_resultados.csv` e
`antes_depois_event_study.csv` no painel e no Drive.

**Referências**

- Cengiz, D.; Dube, A.; Lindner, A.; Zipperer, B. (2019). The effect of minimum wages on low-wage jobs. *Quarterly Journal of Economics*, 134(3).
- Roth, J.; Sant'Anna, P. H. C.; Bilinski, A.; Poe, J. (2023). What's trending in difference-in-differences? *Journal of Econometrics*, 235(2).
- Wing, C.; Freedman, S. M.; Hollingsworth, A. (2024). Stacked difference-in-differences. NBER Working Paper 32054.

---

*Projeto pessoal com dados abertos; não representa posição oficial da PMSP.*
