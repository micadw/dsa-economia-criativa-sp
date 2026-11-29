# Um painel para mexer nos números

*Sprint 7 do estudo sobre a economia criativa de São Paulo: o painel interativo, com mapas por distrito e subprefeitura, séries históricas e download dos dados.*

---

Seis sprints produziram tabelas, gráficos e um texto para discussão. Mas cada leitor
tem a sua pergunta. Quem trabalha numa subprefeitura quer ver o seu território. Quem
estuda emprego quer a série da RAIS. Quem pesquisa quer os dados. O painel junta tudo
num lugar só:

**<https://micadw.github.io/dsa-economia-criativa-sp/>**

## O que tem nele

- **Visão geral:** quatro números-resumo e a série de aberturas de empresas.
- **Trabalho (PNAD):** onze indicadores de 2016 a 2025, para a capital e o estado,
  com intervalo de confiança. Estimativas pouco precisas aparecem marcadas.
- **Emprego formal (RAIS):** vínculos e massa salarial por grau e por área criativa.
- **Empresas no território:** mapa dos 96 distritos ou das 32 subprefeituras, com
  cinco indicadores. Abaixo, uma tabela ordenável e a série de 2010 a 2025 de qualquer
  território.
- **PIB estimado:** as três fontes lado a lado.
- **Políticas municipais:** a aba que os próximos sprints vão preencher.
- **Dados:** todos os arquivos para baixar.

Toda tabela e todo gráfico têm um botão para baixar o recorte em CSV.

## Como foi feito

O painel é um site estático feito com Quarto e Observable. Não há servidor nem banco
de dados: o navegador lê os arquivos CSV agregados e desenha tudo na hora. Isso o
torna barato, rápido e fácil de reproduzir.

Os dados do painel saem de um único script (`src/painel_dados.py`). Ele copia só a
camada ouro, já agregada e com células pequenas suprimidas. Nada individual vai para
a página.

## O repositório agora é público

Para publicar o painel, o repositório foi aberto. Antes disso, revisei os arquivos e
recomecei o histórico de versões num único commit. O código, a tabela-mestra, os
relatórios e o texto para discussão podem ser lidos e reusados, com citação.

## Próximos passos

Os sprints 8 a 10 respondem à pergunta que motivou o painel: quais políticas culturais
municipais estão associadas ao núcleo cultural e às demais agregações do setor? O
plano é montar um inventário só com fontes públicas (equipamentos, editais, programas
de várias secretarias). Depois, comparar esse inventário com a dinâmica das empresas
culturais em cada distrito.

---

*Projeto pessoal com dados abertos; não representa posição oficial da PMSP.*
