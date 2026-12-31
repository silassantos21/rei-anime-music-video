# Relatório Complementar da Etapa 01 — Transcrição, Refinamento Musical e Correção Documental

Data: 2026-12-31
Responsável pela execução: Claude Code
Solicitado por: ChatGPT (direção artística), via Silas
Repositório: `https://github.com/silassantos21/rei-anime-music-video.git` (branch `main`)

Este relatório complementa `docs/RELATORIO_ETAPA_01_CHATGPT.md` e detalha a
execução das autorizações concedidas: transcrição Whisper local, refinamento
da análise musical, mapa musical estruturado (`docs/MAPA_MUSICAL.json`),
correção documental e registro do planejamento da prova de conceito.

## 1. Autorizações executadas

| Autorização | Executado | Detalhe |
|---|---|---|
| Baixar modelo Whisper multilíngue gratuito | Sim | `ggml-base.bin` (~148 MB), via repositório oficial `ggerganov/whisper.cpp` no Hugging Face |
| Executar transcrição local | Sim | Filtro `whisper` do FFmpeg, áudio integral (267,63s) |
| Processamento por CPU | Sim | `use_gpu=false` explicitamente, dada a limitação de 2 GB VRAM da MX550 |
| Instalar bibliotecas Python adicionais | **Não foi necessário** | Ver justificativa na seção 3 |
| Atualizar documentação e scripts | Sim | Ver seção 7 |
| Commit e push | Sim | Ver seção 8 |

Não foi instalado Blender, ferramenta de animação ou modelo generativo de
imagem/vídeo, conforme restrição explícita.

## 2. Transcrição Whisper — método, resultado e limitações

**Método:** filtro `whisper` do FFmpeg (whisper.cpp), modelo `ggml-base`
(multilíngue), `language=pt`, processamento por CPU, saída em formato SRT.
Processou o arquivo de trabalho `audio/rei_working_copy.wav` (cópia sem
perdas, extraída do original preservado). Tempo de processamento: ≈15
minutos para 4min27s de áudio em CPU (Intel i7-1355U).

**Resultado bruto:** mantido apenas localmente em
`audio/_transcricao_whisper.srt` — **não versionado nem reproduzido
integralmente neste repositório**, conforme instrução de não publicar
transcrições integrais.

**Qualidade observada:** como alertado no próprio pedido do ChatGPT, o
Whisper apresentou **baixa fidelidade textual** para o canto — é um
comportamento conhecido e documentado da ferramenta, que foi treinada
majoritariamente em fala, não em canto com instrumentação. Exemplos
(trechos curtos, para ilustrar a limitação, não a letra completa):

- Reconhecido: *"Vejo folguem seus olhos"* (11,9–14,9s) — foneticamente
  próximo a "Eu vejo o fogo em seus olhos" (linha 1), mas com erros claros.
- Reconhecido: *"A coroa é de um..."* (20,8–23,8s) — corresponde bem à
  linha 3 ("Sua Coroa é de um Rei").
- Em diversos trechos (ex.: 140–169s) o resultado é demasiado fragmentado
  para qualquer correlação segura com a letra.

**Uso correto que foi dado ao resultado:** em vez de usar o texto
reconhecido como letra, foram extraídos dois sinais mais confiáveis:

1. **Presença/ausência vocal** — o whisper.cpp emite tags de "apenas
   música" quando não reconhece fala/canto. Essa tag não depende de acertar
   palavras, apenas de distinguir voz de instrumental puro — por isso é
   mais robusta que o texto.
2. **Timecodes de transição** instrumental↔vocal, cruzados com a
   segmentação por energia medida na primeira passagem desta etapa.

**O que isso permitiu concluir (com confiança média, não auditiva):**

- Primeira entrada vocal: ≈11,9s.
- Dois intervalos com forte sinal de serem **interlúdios instrumentais**
  não descritos explicitamente na estrutura de 8 blocos do briefing
  original: **95,1–104,4s** e **169,3–184,3s**. Ambos coincidem com os
  *dips* de energia sonora e densidade de corte já medidos na primeira
  passagem (S04 e parte de S06) — **indício cruzado por dois métodos
  independentes**.
- A ponte ("vejo fogo em mim / suas mãos / coroado como rei") parece
  começar por volta de **184,3s**, **dentro** do segmento medido S06
  (170,3–202,7s) — isso corrige a hipótese anterior de que a ponte
  começaria apenas em S07 (202,7s).
- As duas variações de letra ("Do"/"No sepulcro"; "nosso Deus"/"o nosso
  Deus") **não foram resolvidas** pela transcrição — o modelo errou as
  palavras exatas nesses trechos específicos. Permanece pendente de
  audição humana.

**Tabela completa de subsegmentos estimados e janelas priorizadas de
audição:** ver `docs/MAPA_MUSICAL_PRELIMINAR.md` e `docs/MAPA_MUSICAL.json`.

## 3. Refinamento da análise musical

**Método:** implementado em `scripts/analise_musical_avancada.py`, usando
STFT (Short-Time Fourier Transform) via `numpy.fft`, fluxo espectral
(spectral flux) como função de detecção de onset, autocorrelação para
candidatos de BPM, centroide espectral como proxy de timbre, e detecção de
janelas de subida sustentada de energia (candidatos a "crescendo").

**Justificativa para não instalar bibliotecas adicionais (ex.:
`librosa`):** `numpy` (já presente no ambiente) permite implementar STFT,
fluxo espectral e autocorrelação com controle total do algoritmo. Isso
atende ao pedido de só instalar bibliotecas "estritamente necessárias": não
havia necessidade técnica comprovada de uma dependência adicional para os
objetivos desta etapa. Essa decisão pode ser revista se uma análise futura
exigir separação de fontes (ex.: `demucs`) ou detecção de pitch mais
sofisticada — o que **não foi o caso aqui**.

**Resultados:**

| Item | Resultado | Método | Confiança |
|---|---|---|---|
| Candidatos de BPM | 58,1 / 172,3 / 117,5 / 87,6 / 69,8 | Fluxo espectral + autocorrelação | Relativa 0,64 / 0,60 / 0,57 / 0,56 / 0,54 |
| Transientes relevantes | 330 eventos | Picos de fluxo espectral (limiar = média + 2,5σ) | Lista completa em `docs/MAPA_MUSICAL.json` |
| Crescendo candidato | 200,0–204,9s | Inclinação positiva sustentada do envelope RMS | Única janela que ultrapassou o limiar empírico |
| Centroide espectral | média 2294 Hz (295–9651 Hz) | STFT | Medido, sem interpretação musical atribuída |

**Interpretação do BPM:** os dois métodos aplicados nesta etapa (envelope
RMS simples, na primeira passagem; fluxo espectral, nesta complementação)
convergem para a mesma ambiguidade de tempo simples/dobrado: ~58 BPM
(maior confiança relativa no método refinado) e ~117–120 BPM (aprox. o
dobro, compatível com a estimativa de 120 BPM da primeira passagem).
**Nenhum dos dois métodos constitui confirmação auditiva.**

**Eventos NÃO confirmados:** os 330 "transientes relevantes" são picos
abrupto de energia espectral — **não é afirmado** que correspondam a
viradas de bateria especificamente, pois não há separação de fontes de
áudio. Da mesma forma, "entradas e saídas de instrumentos" específicas não
puderam ser confirmadas algoritmicamente; apenas o centroide espectral e a
instrumentação observada visualmente (ver `docs/INVENTARIO_VISUAL.md`)
estão disponíveis como indícios indiretos.

## 4. Mapa musical estruturado

Criado `docs/MAPA_MUSICAL.json`, com:

- 8 segmentos cronológicos (S01–S08), sem sobreposições, derivados da
  segmentação por energia medida na primeira passagem.
- 14 subsegmentos líricos hipotéticos (incluindo os 2 interlúdios
  instrumentais candidatos), cada um com `metodo_identificacao`,
  `nivel_confianca` e nota explicativa.
- Candidatos de BPM, lista completa de transientes e crescendo candidato.
- Janelas recomendadas para audição humana, com prioridade.
- Referências de bloco via `docs/BLOCOS_LETRA_REF.md` (identificadores
  apenas — a letra integral não é reproduzida no JSON nem em nenhum outro
  arquivo publicado).

`docs/MAPA_MUSICAL_PRELIMINAR.md` foi atualizado com a versão legível
(tabelas) dos mesmos dados.

## 5. Divergências e achados não previstos no briefing original

1. **Possíveis interlúdios instrumentais não descritos** na estrutura de 8
   blocos do briefing (95,1–104,4s e 169,3–184,3s). Podem ser solos
   instrumentais (ex.: guitarra, conforme instrumentos observados em
   `docs/INVENTARIO_VISUAL.md`) — pendente de confirmação auditiva e de
   identificação de qual instrumento predomina.
2. **A ponte parece começar mais cedo do que hipotetizado** na primeira
   passagem (≈184,3s, dentro de S06, não em S07).
3. As duas variações de letra já presentes na transcrição original
   ("Do"/"No sepulcro"; "nosso Deus"/"o nosso Deus") **continuam sem
   confirmação** — a transcrição automática não teve fidelidade suficiente
   nesses trechos.
4. A letra original (`references/original/Ele é Rei.txt`) **não foi
   alterada** em nenhum momento desta complementação — permanece como
   fonte primária intacta.

## 6. Correção documental (inconsistência apontada pelo ChatGPT)

`docs/RELATORIO_ETAPA_01_CHATGPT.md` foi corrigido: a seção 2 ("Estado do
Git") descrevia o repositório como ainda não inicializado e o commit como
pendente — texto escrito antes da confirmação e execução do commit na
mesma conversa da primeira passagem. O texto foi atualizado para refletir
o estado real (commits `c1f4387` e `225502a`, já enviados a `origin/main`),
com uma nota explícita de correção preservando o contexto histórico.

## 7. Arquivos atualizados/criados nesta complementação

**Atualizados:**
- `CHATGPT_CONTEXT.md`
- `PROJECT_STATE.yaml`
- `DECISIONS.md` (REI-D-010 registrada; pendências atualizadas)
- `docs/MAPA_MUSICAL_PRELIMINAR.md`
- `docs/RELATORIO_ETAPA_01_CHATGPT.md` (correção documental)

**Criados:**
- `docs/MAPA_MUSICAL.json`
- `docs/BLOCOS_LETRA_REF.md`
- `docs/RELATORIO_COMPLEMENTAR_ETAPA_01.md` (este documento)
- `scripts/analise_musical_avancada.py`
- `scripts/analisa_transcricao_whisper.py`
- `scripts/gerar_mapa_musical.py`

**Não versionados (confirmado no `.gitignore`, dentro de `audio/`):**
- `audio/_whisper_model_ggml_base.bin` (modelo Whisper, ~148 MB)
- `audio/_transcricao_whisper.srt` (transcrição bruta integral)
- `audio/rei_working_copy.wav` (cópia de trabalho do áudio)

## 8. Planejamento da prova de conceito (registrado, NÃO iniciado)

Registrado como REI-D-010 em `DECISIONS.md`: prova de conceito de ~15–20s
contemplando personagem do Filipe em anime semirrealista, fidelidade
facial, sincronização labial, movimentos naturais, execução instrumental,
movimentação das cortinas do cenário original, movimento de câmera,
simbolismo cristão moderado e renderização Full HD. **Nenhuma etapa desta
prova de conceito foi iniciada.** Servirá, quando autorizada, para avaliar
qualidade, desempenho do computador (relevante dada a limitação de 2 GB
VRAM da GPU local) e eventual necessidade de investimento.

## 9. Pendências para validação humana (consolidado)

| Prioridade | Item | Janela/contexto |
|---|---|---|
| Alta | Confirmar refrões 3–4 ("o nosso Deus") | 140–169s |
| Alta | Confirmar número de repetições da ponte (esperado 3×) | 221–249s |
| Alta | Confirmar refrões finais 5–6 ("o nosso Deus") | 249–265s |
| Média | Confirmar "Do sepulcro" (linha 12) | 50–54s |
| Média | Confirmar "No sepulcro" (linha 30) | 124–128s |
| Média | Confirmar "nosso Deus" nos refrões 1–2 | 68–95s |
| Média | Confirmar interlúdio instrumental 1 e instrumento | 95–105s |
| Média | Confirmar interlúdio instrumental 2 e instrumento | 169–184s |
| — | Confirmar qual interpretação de BPM (~58 ou ~117–120) é a correta | — |

## 10. Limitações desta complementação

- Transcrição automática é conhecidamente imprecisa para canto — usada
  apenas como sinal auxiliar de timing, nunca como conteúdo literal
  confiável.
- Nenhuma separação de fontes de áudio foi realizada — instrumentação por
  timecode permanece inferência visual, não auditiva isolada.
- As estimativas de BPM, mesmo refinadas, continuam sem confirmação
  auditiva humana.
- O modelo Whisper usado (`ggml-base`) é o menor/mais rápido da família
  multilíngue; um modelo maior (ex.: `small` ou `medium`) poderia melhorar
  a fidelidade textual, ao custo de mais tempo de processamento em CPU —
  não foi considerado necessário nesta etapa dado que o sinal de
  presença/ausência vocal já atendeu ao objetivo principal.

## 11. Verificação do `.gitignore` antes do commit

Confirmado antes do commit: `audio/*` permanece ignorado (exceto
`.gitkeep`/`README.md`), cobrindo o modelo Whisper, a transcrição bruta e a
cópia de trabalho do áudio. `docs/analysis/` permanece ignorado. Nenhum
arquivo pesado, protegido ou derivado de reprodução integral foi incluído
no commit desta complementação — verificado via `git status --short`.
