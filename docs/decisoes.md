# Registro de decisões

| Data | Decisão | Motivo | Efeito |
| --- | --- | --- | --- |
| 2026-11-28 | Base do recorte: 72 classes CNAE do SIIC/IBGE (tabela-mestra v0) | Lista oficial e pública; a Firjan não publica seus códigos | Áreas e segmentos Firjan como proposta a validar |
| 2026-11-28 | Só dados públicos; ISS por código de serviço fica fora do estudo | Sigilo fiscal (CTN, art. 198) e regra do projeto | ISS por código fora do repo, do Drive pessoal e do GitHub |
| 2026-11-29 | **Excluir a classe 73.19-0 (atividades de publicidade não especificadas anteriormente) do recorte** — tabela-mestra v1, 71 classes | Inclui promoção de vendas e marketing direto; respondeu por quase todo o salto de 14 mil vínculos na área Consumo em 2022 (RAIS: 17.572 em 2021, 28.552 em 2022), sem relação com produção cultural | Rerrodar RAIS, CNPJ, CEMPRE e PIB estimado com a v1. A PNAD não separa a classe (CNAE-Dom 73010 junta toda a publicidade) e fica como está, com nota |

## 2026-11-29 — Territorialização do CNPJ (Sprint 6)

- Distrito atribuído pelo centroide do CEP (`br_bd_diretorios_brasil.cep`) dentro do setor censitário 2022; subprefeitura pela tabela oficial SMUL (`ref/distrito_subprefeitura.csv`, Lei 11.220/1992).
- Retrato do CNPJ: maio/2026 (último gratuito na Base dos Dados). Série 2010–2025 reconstruída por data de início e data de situação cadastral.
- Saídas públicas: MEI só em totais; células de 1 a 4 suprimidas; sem pontos individuais.
- CEP sem coordenada fica em `sem_distrito` (6% do núcleo; 7% do total).

## 2026-11-30 — Antes e depois (Sprint 9)

- DiD escalonado empilhado com pesos corretivos (Wing, Freedman e Hollingsworth, 2024); janela −4..+5; controles nunca tratados; FE distrito×bloco e ano×bloco.
- Especificação principal: FE ano×área da Lei 16.496/2016×bloco (compara distritos de renda parecida). Sem ela, o resultado reflete composição (sinal igual em atividades não culturais).
- Desfecho em CNPJ sem supressão só no cálculo; saídas publicam apenas coeficientes.
- Fomento à Periferia: amostra restrita às Áreas 2 e 3.
