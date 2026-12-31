# Mapa Musical Preliminar — "Ele é Rei" (Filipe Marques)

> Documento gerado na Etapa 01 (auditoria técnica). Contém dados medidos,
> estimativas algorítmicas e hipóteses explicitamente marcadas como
> **pendentes de validação**. Nenhum timecode foi inventado: todos vêm de
> ferramentas determinísticas (FFprobe, `silencedetect`, filtro de cena do
> FFmpeg) ou do script `scripts/analise_audio.py` (estimativa algorítmica).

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
| BPM estimado (algorítmico) | 120,0 BPM | `scripts/analise_audio.py` (autocorrelação do envelope RMS) — **confiança relativa baixa (~0,20)** |

**Observação sobre o BPM:** a confiança do pico de autocorrelação é baixa.
Isso é esperado em baladas com andamento sentido mais lento que o andamento
métrico detectado (ambiguidade comum de dobra/metade de tempo). **Valor
pendente de confirmação auditiva ou por ferramenta dedicada de detecção de
batida.**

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

## Variações de letra identificadas no texto fornecido (não inventadas — já presentes na transcrição original)

- Linha 12: **"Do sepulcro"** — Linha 30: **"No sepulcro"** (a transcrição já
  diferencia as duas ocorrências).
- Linhas 18/22: **"Poderoso é nosso Deus"** — Linhas 36/40/59/62:
  **"Poderoso é o nosso Deus"** (a transcrição já diferencia abertura/ponte
  dos refrões finais).

Essas diferenças **já estão na transcrição recebida**, preservada
integralmente em `references/original/Ele é Rei.txt`. O que está pendente é
confirmar se correspondem exatamente ao que é cantado na gravação — isso
requer audição humana dedicada ou transcrição assistida (ver pendências).

## Instrumentação observável (visual, não confirmada por isolamento de áudio)

Quadros extraídos nos pontos médios de cada bloco de alta energia mostram,
de forma consistente: vocalista principal (jaqueta branca sobre camiseta
preta), guitarra elétrica semi-acústica (corpo oco, acabamento natural),
violão e piano de cauda. Não foi feita separação de fontes de áudio para
confirmar qual instrumento soa em cada timecode — ver `docs/INVENTARIO_VISUAL.md`.

## Pendências explícitas desta etapa

1. Validação auditiva humana (ou transcrição assistida, ex.: filtro
   `whisper` do FFmpeg com modelo ggml, ainda não baixado) das variações de
   letra e das fronteiras estrofe/refrão/ponte.
2. Confirmação ou correção do BPM estimado (confiança atual baixa).
3. Nenhuma separação de fontes de áudio foi realizada — instrumentação por
   timecode é inferência visual, não auditiva isolada.
