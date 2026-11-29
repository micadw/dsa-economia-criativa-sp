# Antes de contar, decidir o que conta

*Sprint 0 do estudo sobre a economia criativa de São Paulo: a estrutura e a primeira decisão de método.*

---

Quem quer medir a economia criativa de uma cidade esbarra primeiro numa pergunta
simples: o que entra na conta? Uma editora entra. Uma gráfica que imprime os livros
dela, talvez. Uma loja de celulares, quase ninguém diria que sim. A resposta muda o
número final mais do que qualquer modelo.

Este sprint montou a estrutura do estudo e tomou essa primeira decisão. O estudo vai
medir o setor na capital paulista por três caminhos, todos com dados oficiais: o
trabalho com carteira (RAIS), o trabalho total, incluindo o informal (PNAD Contínua),
e as empresas, incluindo os MEI (CNPJ e Cadastro Central de Empresas do IBGE).

## A lista que já existe

Para definir o que conta, parti da lista que o IBGE usa no seu Sistema de Informações
e Indicadores Culturais: 72 classes de atividade econômica, separadas em atividades
culturais centrais, como artes cênicas, edição de livros e cinema, e periféricas,
como impressão, telecomunicações e software. A lista é pública, oficial e usada há
mais de uma década, o que permite comparar São Paulo com outras capitais.

A Firjan, referência mais citada no tema, organiza o setor em 13 segmentos e quatro
áreas: consumo, mídias, cultura e tecnologia. Desde 2012 ela mede principalmente pelas
ocupações, e não pelas atividades das empresas. O relatório não publica a lista de
códigos. Por isso, a correspondência entre as classes do IBGE e os segmentos da Firjan
entra nesta versão como proposta, a validar.

## Só dados públicos

O estudo tem uma regra: só entra o que qualquer pessoa consegue baixar. A arrecadação
de ISS por tipo de serviço, que o estudo do Rio usou, tem sigilo fiscal e fica de fora.
Aqui entra apenas o que a Prefeitura já publica, como a renúncia de ISS.

## O que vem a seguir

O próximo sprint usa a PNAD Contínua para estimar quantas pessoas trabalham na cultura
na capital e quantas estão fora da carteira. O teste de partida é reproduzir o número
do IBGE: em 2024, 10,1% dos ocupados da cidade estavam no setor cultural.

---

*Este texto expressa opinião pessoal e usa apenas publicações e dados públicos. Não
representa a Prefeitura de São Paulo nem qualquer de seus órgãos. Licença CC BY 4.0.*

**Entregas do sprint:** pastas no Drive (bronze, prata, ouro, textos); repositório
`dsa-economia-criativa-sp` com template do Plano Mestre; `ref/tabela_mestra_v0.csv`
(72 classes: 48 centrais, 24 periféricas; 15 no núcleo, 31 criativas, 26 ampliadas);
módulos `src/pnad.py` e `src/rais.py`; notebooks 001-003; esqueleto do TD em `paper/`.

**Fontes:** IBGE, SIIC 2011-2022, Notas técnicas, Quadro 1; IBGE, SIIC 2013-2024;
Firjan, Mapeamento da Indústria Criativa 2022 (Nota Metodológica) e 2025.
