# Guia inicial de visemas — Filipe Marques (REI-CH-001-VIS-V01)

**Estado: VIS-V02 aprovada (REI-D-022), validação de movimento pendente.** A prancha é um conjunto customizado inicial para animação 2D, não uma correspondência exaustiva de fonemas. Não exige serviço externo. Fonte visual privada: COR-V01, FACE-V01, EXPR-V02 e quadros fornecidos do clipe; não publicar os assets.

## Mapeamento proposto
| ID | Grupo | Forma base |
|---|---|---|
| 01 | Repouso | Lábios relaxados, boca fechada |
| 02 | M/B/P | Lábios fechados em contato |
| 03 | F/V | Incisivos superiores próximos/em contato com lábio inferior |
| 04 | A | Boca aberta, não arredondada; mandíbula baixa |
| 05 | É | Abertura média, lábios não arredondados |
| 06 | Ê | Abertura menor, lábios não arredondados |
| 07 | I | Lábios mais estendidos, abertura pequena |
| 08 | Ó | Abertura arredondada média |
| 09 | Ô/U | Lábios arredondados; variar abertura e protrusão por interpolação |
| 10 | S/Z | Dentes próximos, passagem de ar estreita |
| 11 | CH/J | Abertura estreita, discretamente arredondada |
| 12 | L/T/D/N | Configuração alveolar; língua visível principalmente em L |

## Aplicação
- Os rótulos são aproximações de sons, não letras de forma literal. Usar pronúncia efetivamente cantada, incluindo variações regionais.
- Vogais nasais, semivogais, R, K/G, LH/NH e variantes africadas de T/D podem compartilhar formas ou exigir transições/complementos; não inventar visemas exclusivos sem teste. Não mostrar a língua como em L para toda consoante do grupo.
- Preservar o bigode, com movimento discreto acompanhando o lábio superior, e a abertura natural da mandíbula. Aplicar expressividade de forma separada a fim de não transformar cada visema em uma emoção.
- O canto prolonga/modifica vogais; sincronizar com o áudio user-provided, não apenas texto ou duração estimada por sílaba. A prancha ainda não está animada.
- Visemas são agrupamentos visuais de fonemas, não relação de 1 para 1. Referência geral: https://learn.microsoft.com/azure/ai-services/speech-service/how-to-speech-synthesis-viseme (não implica adoção do Azure ou custo).

## Revisão visual de VIS-V01
A prancha tem 12 células e rótulos corretos. O painel L/T/D/N não evidencia claramente a ponta da língua elevada para /l/, e a distinção entre repouso e M/B/P é sutil. Corrigir ou complementar conforme a necessidade antes de tratar o guia como asset técnico definitivo. Ô/U compartilham uma célula inicial; avaliar separação no teste de canto. Nenhum alinhamento temporal foi realizado.

## Revisão VIS-V02 (REI-D-021)
Silas autorizou ajustes pontuais em M/B/P (fechamento dos lábios mais evidente) e L/T/D/N (elevação natural da ponta da língua, exemplar de L, não protrusão). Os outros dez visemas devem manter o desenho de VIS-V01. A revisão não valida ainda transições, tempos ou rig.

Revisão final de VIS-V02: após duas passagens de edição, M/B/P apresenta fechamento mais nítido e o exemplar L apresenta língua elevada. Há variações leves de renderização nas demais células, verificadas por comparação de pixels; manter os dez painéis originais de VIS-V01 como fonte técnica e os dois corrigidos de VIS-V02, aprovada por Silas, para preservar identidade literal. Apenas L usa essa elevação explícita; ajustar T/D/N conforme contexto na animação.
