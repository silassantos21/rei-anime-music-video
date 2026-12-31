# Mapa Musical Preliminar — "Ele é Rei" (Filipe Marques)

> Documento gerado na Etapa 01 e complementado na revisão solicitada pelo
> ChatGPT (transcrição Whisper + refinamento da análise musical). Contém
> dados medidos, estimativas algorítmicas e hipóteses explicitamente
> marcadas como **pendentes de validação**. Nenhum timecode foi inventado:
> todos vêm de ferramentas determinísticas (FFprobe, `silencedetect`, filtro
> de cena e filtro `whisper` do FFmpeg) ou dos scripts `scripts/analise_audio.py`,
> `scripts/analise_musical_avancada.py` e `scripts/analisa_transcricao_whisper.py`
> (estimativas algorítmicas). Versão estruturada equivalente em
> `docs/MAPA_MUSICAL.json`. Identificadores de bloco de letra definidos em
> `docs/BLOCOS_LETRA_REF.md` (a letra integral não é reproduzida aqui).

## Dados medidos (fonte primária)

| Campo | Valor | Fonte |
|---|---|---|
| Duração total | 267,633 s (4min 27,63s) | FFprobe (stream + format) |
| Resolução | 1920×1080 | FFprobe |
| FPS | 24000/1001 ≈ 23,976 | FFprobe |
| Codec vídeo | H.264 High Profile, 1 505 762 bps | FFprobe |
| Codec áudio | AAC-LC, 44 100 Hz, estéreo, 127 999 bps | FFprobe |
| Mudanças de plano detectadas | 139 cortes (limiar de cena 0,25) | Filtro `scene` do FFmpeg |
| Silêncios detectados (< -35 dB, ≥0,3s) | 0,00–0,99s e 266,41–267,63s (apenas abertura e fade final) | `silencedetect` |
| BPM estimado — método 1 (algorítmico) | 120,0 BPM | `scripts/analise_audio.py` (autocorrelação do envelope RMS) — confiança relativa ~0,20 |
| BPM estimado — método 2 (algorítmico, refinado) | 58,1 / 117,5 / 172,3 BPM (candidatos) | `scripts/analise_musical_avancada.py` (fluxo espectral via STFT + autocorrelação) — confianças relativas 0,64 / 0,57 / 0,60 |

**Observação sobre o BPM:** dois métodos independentes convergem para a
mesma ambiguidade de tempo simples/dobrado: o candidato de maior confiança
do método 2 (~58 BPM) e o candidato ~117,5 BPM (quase exatamente o dobro)
são consistentes com o valor de 120 BPM do método 1. **Isso aumenta a
plausibilidade da faixa ~58–120 BPM, mas nenhum dos dois métodos é uma
confirmação auditiva.** Pendente de validação humana para decidir qual
pulsação (58 ou ~117–120) corresponde à sensação métrica real da música.

## Segmentação por energia medida + densidade de cortes

Segmentos delimitados pelas transições medidas do envelope de energia RMS
(janela de 0,1s, limiar normalizado 0,55) e cruzados com a densidade de
mudanças de plano no mesmo intervalo.

| ID | Início | Fim | Duração | Energia | Cortes/s | Observação objetiva |
|---|---|---|---|---|---|---|
| S01 | 0,00s | 0,99s | 0,99s | silêncio medido | 0,00 | Abertura/fade-in medido |
| S02 | 0,99s | 28,30s | 27,31s | abaixo do limiar alto | 0,40 | Energia crescente, pré-clímax |
| S03 | 28,30s | 96,50s | 68,20s | acima do limiar (bloco 1) | 0,54 | Bloco sustentado de alta energia |
| S04 | 96,50s | 104,40s | 7,90s | abaixo do limiar (dip curto) | 0,63 | Queda breve de energia sonora, mas edição permanece rápida |
| S05 | 104,40s | 170,30s | 65,90s | acima do limiar (bloco 2) | 0,58 | Bloco sustentado de alta energia |
| S06 | 170,30s | 202,70s | 32,40s | abaixo do limiar (dip longo) | 0,31 | Única região com queda simultânea de energia sonora **e** de ritmo de corte — indício mais forte de seção contrastante (possível ponte/respiro) |
| S07 | 202,70s | 265,20s | 62,50s | acima do limiar (bloco 3) | 0,59 | Bloco de maior duração acima do limiar, consistente com clímax final |
| S08 | 265,20s | 267,63s | 2,43s | silêncio medido | 0,41 | Fade-out medido |

## Correspondência hipotética com a estrutura da letra (NÃO CONFIRMADA)

A letra fornecida tem 8 blocos (ver `references/original/Ele é Rei.txt`):
abertura, véu/terremoto/túmulo, pedra removida/anjo, refrão×2, retorno às
estrofes, refrão×2, ponte×3, refrão final×2. O número de blocos (8) é
proximo ao número de segmentos medidos por energia (8, incluindo os dois
silêncios de borda), mas essa coincidência **não constitui confirmação**.

| Segmento medido | Hipótese de seção musical | Confiança | Pendência |
|---|---|---|---|
| S01 (0,00–0,99s) | Silêncio inicial / contagem | alta (é medido) | — |
| S02 (0,99–28,30s) | Abertura instrumental + 1ª estrofe ("fogo em seus olhos...") | baixa | Confirmar entrada vocal exata |
| S03 (28,30–96,50s) | Estrofes 2–3 (véu/terremoto; pedra removida) + 1º refrão×2 | baixa | Confirmar fronteiras estrofe/refrão |
| S04 (96,50–104,40s) | Transição entre blocos de refrão e retorno às estrofes | baixa | Confirmar |
| S05 (104,40–170,30s) | Retorno às estrofes (véu/sepulcro) + 2º refrão×2 | baixa | Confirmar |
| S06 (170,30–202,70s) | Possível ponte ou respiro antes da ponte final | média (reforçada por 2 métricas independentes) | Confirmar conteúdo lírico |
| S07 (202,70–265,20s) | Ponte ("fogo, cura, coroação"×3) + refrão final×2 | baixa | Confirmar |
| S08 (265,20–267,63s) | Encerramento/fade | alta (é medido) | — |

## Transcrição Whisper — o que ela confirma e o que não confirma

Foi executada transcrição automática local com o filtro `whisper` do
FFmpeg (whisper.cpp, modelo `ggml-base`, multilíngue, processamento por
CPU), cobrindo o áudio integral (0–267,63s). A transcrição **não é
reproduzida neste documento público** (conteúdo bruto mantido apenas
localmente em `audio/_transcricao_whisper.srt`, fora do Git).

**O que o Whisper confirma com utilidade, independente da precisão das
palavras:** a tag especial de "apenas música" (sem fala/canto reconhecido)
emitida pelo modelo é um sinal de presença/ausência vocal que não depende
de acertar o conteúdo cantado. Esse sinal foi cruzado com a segmentação por
energia medida:

- **95,1–104,4s:** 4 de 4 trechos marcados como "apenas música" — coincide
  quase exatamente com o *dip* de energia medido S04 (96,50–104,40s).
  **Indício cruzado (2 métodos independentes) de um interlúdio instrumental
  não descrito explicitamente na estrutura de 8 blocos do briefing
  original.**
- **169,3–184,3s:** maioria dos trechos marcados como "apenas música" —
  sobreposto à primeira metade do *dip* medido S06 (170,30–202,70s).
  Também candidato a interlúdio/solo instrumental.
- A partir de **~184,3s**, dentro do próprio segmento S06, o Whisper volta
  a reconhecer conteúdo vocal cujo texto (ainda que impreciso) corresponde
  foneticamente às linhas da ponte ("vejo fogo", "suas mãos", "coroado
  como rei"). **Correção em relação à hipótese anterior:** a ponte parece
  começar dentro de S06, não apenas em S07 como havia sido hipotetizado na
  primeira passagem desta etapa.

**O que o Whisper NÃO confirma com confiança:** o conteúdo textual
palavra-a-palavra. O modelo erra sistematicamente em trechos cantados
(comum e esperado — ver `docs/RELATORIO_COMPLEMENTAR_ETAPA_01.md`). Por
isso, a correspondência de cada subsegmento à letra abaixo foi feita por
**correlação fonética manual** (comparação entre o texto reconhecido,
mesmo impreciso, e a letra original), não por confiança automática do
modelo, e permanece classificada como estimativa.

### Subsegmentos líricos estimados (ver também `docs/MAPA_MUSICAL.json`)

| Bloco (ver `docs/BLOCOS_LETRA_REF.md`) | Início (s) | Fim aprox. (s) | Confiança | Nota |
|---|---|---|---|---|
| L-ABERTURA | 11,9 | 29,7 | média | 3 trechos com correspondência fonética plausível às linhas 1–3 |
| L-VEU-1 | 29,7 | 47,5 | média | Início coincide com limite de energia medido (28,30s) |
| L-PEDRA-1 | 47,5 | 68,0 | média | "pedra removida"/"porque procura" reconhecidos |
| L-REFRAO-1 | 68,0 | 83,0 | baixa | Conteúdo muito fragmentado |
| L-REFRAO-2 | 83,0 | 95,1 | média | Palavra "deus" reconhecida isoladamente (~89,1s) |
| INTERLÚDIO-INSTRUMENTAL-1 | 95,1 | 104,4 | média-alta | Ver acima — cruzamento com dip de energia S04 |
| L-VEU-2 | 107,0 | 122,0 | média | "a terra", "terra tremendo", "túmulo vazio está" |
| L-PEDRA-2 | 122,0 | 140,0 | média | "pedra removida"/"procura" reconhecidos novamente |
| L-REFRAO-3 + L-REFRAO-4 | 140,0 | 169,3 | baixa | **Prioridade alta de audição** — nenhuma palavra-chave reconhecida |
| INTERLÚDIO-INSTRUMENTAL-2 | 169,3 | 184,3 | média | Ver acima — cruzamento com dip de energia S06 |
| L-PONTE-1 | 184,3 | 202,1 | média-alta | "vejo fogo em mim"/"coroado como rei" — correspondência clara |
| L-PONTE-2 | 202,1 | 221,0 | média | Repetição da ponte reconhecida (~209–215s) |
| L-PONTE-3 | 221,0 | 249,0 | baixa | **Prioridade alta de audição** — 3ª repetição não confirmada |
| L-REFRAO-5 + L-REFRAO-6 | 249,0 | 265,2 | baixa | **Prioridade alta de audição** — conteúdo fragmentado |

### Janelas recomendadas para audição humana (priorizadas)

| Janela | Motivo | Prioridade |
|---|---|---|
| 50–54s | Confirmar "Do sepulcro" (linha 12) | média |
| 124–128s | Confirmar "No sepulcro" (linha 30) | média |
| 68–95s | Confirmar "nosso Deus" nos refrões 1–2 | média |
| 140–169s | Nenhuma palavra-chave reconhecida; confirmar refrões 3–4 | **alta** |
| 95–105s | Confirmar interlúdio instrumental e instrumento predominante | média |
| 169–184s | Confirmar interlúdio instrumental e instrumento predominante | média |
| 221–249s | Confirmar número exato de repetições da ponte (esperado 3×) | **alta** |
| 249–265s | Confirmar "o nosso Deus" nos refrões finais 5–6 | **alta** |

## Variações de letra identificadas no texto fornecido (não inventadas — já presentes na transcrição original)

- Linha 12: **"Do sepulcro"** — Linha 30: **"No sepulcro"** (a transcrição já
  diferencia as duas ocorrências).
- Linhas 18/22: **"Poderoso é nosso Deus"** — Linhas 36/40/59/62:
  **"Poderoso é o nosso Deus"** (a transcrição já diferencia abertura/ponte
  dos refrões finais).

Essas diferenças **já estão na transcrição recebida**, preservada
integralmente em `references/original/Ele é Rei.txt`. A transcrição Whisper
executada nesta complementação **não conseguiu resolver** nenhuma das duas
variações: o modelo errou sistematicamente as palavras exatas nesses
trechos específicos ("sepulcro" e "nosso/o nosso Deus" não foram
reconhecidos com clareza suficiente em nenhuma das ocorrências). Permanece
**pendente de audição humana dedicada** nas janelas listadas acima.

## Instrumentação observável (visual, não confirmada por isolamento de áudio)

Quadros extraídos nos pontos médios de cada bloco de alta energia mostram,
de forma consistente: vocalista principal (jaqueta branca sobre camiseta
preta), guitarra elétrica semi-acústica (corpo oco, acabamento natural),
violão e piano de cauda. Não foi feita separação de fontes de áudio para
confirmar qual instrumento soa em cada timecode — ver `docs/INVENTARIO_VISUAL.md`.

## Eventos sonoros relevantes (refinamento algorítmico)

- **330 transientes espectrais** detectados (picos de fluxo espectral via
  STFT, limiar = média + 2,5 desvios-padrão) — lista completa em
  `docs/MAPA_MUSICAL.json`. São picos abruptos de energia espectral; **não
  confirmam isoladamente** viradas de bateria, entradas de instrumento
  específico ou qualquer evento nomeado.
- **1 janela de crescendo sustentado** detectada: 200,0–204,9s (subida
  consistente de energia RMS ao longo de ~5s). Coincide com a transição
  para o bloco de maior energia (S07, clímax final) — consistente com a
  hipótese de uma construção antes do clímax, mas não confirma conteúdo
  musical específico.
- Introdução instrumental pura (sem qualquer sinal vocal, nem mesmo
  fragmentado): 0,00–11,88s, segundo o primeiro reconhecimento de voz do
  Whisper. Consistente com o silêncio medido (0,00–0,99s) seguido de
  instrumental.

## Pendências explícitas desta etapa

1. Validação auditiva humana nas janelas priorizadas (ver tabela acima),
   especialmente as duas variações de letra e os trechos sem nenhuma
   palavra-chave reconhecida (140–169s, 249–265s) e a confirmação do número
   de repetições da ponte (221–249s).
2. Confirmação ou correção do(s) BPM estimado(s) — dois métodos convergem
   para a mesma ambiguidade ~58/~117 BPM, mas nenhum foi confirmado por
   audição humana.
3. Nenhuma separação de fontes de áudio foi realizada — instrumentação por
   timecode é inferência visual, não auditiva isolada.
4. Confirmar se os dois intervalos candidatos a interlúdio instrumental
   (95,1–104,4s e 169,3–184,3s) são de fato passagens sem canto, e qual
   instrumento predomina em cada um.
5. A transcrição Whisper (modelo `ggml-base`) apresentou baixa fidelidade
   textual para o canto, como esperado para este tipo de material — ver
   `docs/RELATORIO_COMPLEMENTAR_ETAPA_01.md` para detalhes e limitações do
   método.
