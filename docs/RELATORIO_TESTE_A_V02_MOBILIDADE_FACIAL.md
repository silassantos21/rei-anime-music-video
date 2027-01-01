# Relatório — Teste A V02 de mobilidade facial (REI-CH-001, Filipe Marques)

Executado a partir de `references/private/filipe/updates/teste_a_v02/PROMPT_CLAUDE_TESTE_A_V02.md`,
após Silas e ChatGPT aprovarem a prancha complementar **REI-CH-001-EYE-V01**
(quatro estados oculares: abertos, parciais, quase fechados, fechados) e
autorizarem a execução exclusiva do Teste A V02 (A0/A1/A2), com o
diagnóstico de que a V01 teve **viabilidade computacional aprovada** mas
**aprovação artística negada** (piscada com dobra visível em um olho,
sorriso ainda parecendo deformação digital).

Aprovação artística final desta V02 continua pendente de avaliação de
ChatGPT e Silas — este documento registra apenas o que foi efetivamente
implementado e medido.

## 0. Integridade e importação do pacote incremental

- `rei-anime-music-video_teste_A_V02.zip` (em `Downloads/`) e a cópia já
  extraída em `references/private/filipe/updates/teste_a_v02/` foram
  conferidas: os 4 itens de `MANIFESTO_SHA256_TESTE_A_V02.txt` (índice
  incremental, leia-me, o próprio prompt e `REI-CH-001-EYE-V01.png`)
  batem exatamente, tanto extraindo o ZIP numa pasta isolada de trabalho
  quanto comparando com a cópia já presente no repositório. Nenhuma
  divergência, nenhuma colisão de nome com conteúdo diferente.
- O destino (`references/private/filipe/`) está protegido pelo `.gitignore`
  (`/references/private/`), confirmado via `git check-ignore -v`.
- O pacote original de 21 itens (`INDICE_ASSETS.json`,
  `MANIFESTO_SHA256.txt`) **não foi alterado**. A nova referência foi
  registrada em `references/private/filipe/INDICE_SUPLEMENTAR_V02.json`
  (arquivo novo, também ignorado pelo Git), sem tocar nos hashes/índice
  originais.
- `REI-CH-001-EYE-V01.png` (1774×887, 2.037.744 bytes) decodifica
  corretamente (Pillow/OpenCV) e corresponde ao hash do manifesto próprio.

## 1. Estado herdado da V01 e diagnóstico que motivou a V02

- V01: 84 quadros, 1280×720, 24fps, 3,5s, CPU, R$ 0 — viabilidade
  computacional aprovada.
- Reprovação artística: a pose `blink_full` (piscada "quase fechada" por
  deformação, `eye_*_upper` deslocado 20–22px) deforma visivelmente um dos
  olhos; o sorriso ainda lia como "deformação digital".
- **Auditoria independente do ChatGPT, reproduzida exatamente nesta sessão**
  (`scripts/mobilidade_facial/jacobian_audit.py`, executado sobre
  `rig.py` da V01 sem nenhuma alteração): o campo de deformação TPS inverso
  usado por `blink_full` tem **determinante Jacobiano ≤ 0 em 463 das 70.500
  amostras** da região retangular central da máscara dos olhos (mínimo
  **-4,920074...**, ou seja "-4,92" como reportado) — uma dobra real da
  malha, não um defeito cosmético. `blink_partial`, `brow_up`,
  `smile_discreet` e `gaze_shift_R` tiveram **0 amostras não positivas**,
  reproduzindo também esse resultado exatamente. Esses números são
  diagnóstico da implementação da V01, não meta nem medição da V02.
- Confirmado experimentalmente nesta sessão (ver seção 3): medir ausência de
  vazamento fora da máscara (como a V01 fez) **não prova** ausência de dobra
  dentro dela — os dois testes são independentes e ambos são necessários.

## 2. Referências usadas e identidade

- **COR-V01** continua a única matriz de textura/cor facial.
- **SK-V04** como referência anatômica permanente; **ANIME-V02** como
  referência estilística.
- **EXPR-V02** usada apenas como guia geométrico para o sorriso (nunca como
  fonte de pixel).
- **EYE-V01** usada estritamente para (a) orientação geométrica da
  mobilidade ocular e (b) um recorte **local** da prega/cílio da pálpebra
  fechada (linha de arte, não o olho nem o rosto inteiro), adaptado em
  escala/posição/cor a COR-V01 — nunca substituindo a região inteira dos
  olhos ou do rosto.
- Nenhuma referência aprovada foi sobrescrita, redesenhada ou reclassificada.
  Identidade (formato dos olhos/sobrancelhas, nariz, bigode, cabelo, idade
  aparente, queixo, mandíbula, assimetrias, cores) preservada em todas as
  poses — ver verificações objetivas na seção 4.

## 3. Implementação técnica

Código novo em `scripts/mobilidade_facial/` (V01 preservado e reutilizado,
não modificado):

- **`jacobian_audit.py`** — calcula o determinante do Jacobiano do campo de
  deformação TPS inverso (`map_x, map_y` de `displacement_field_bbox`) por
  diferenças finitas centrais (`np.gradient`), contando amostras com
  `det ≤ 0` numa região retangular (o retângulo duro da máscara, antes do
  feather). Reproduz exatamente o achado do ChatGPT sobre a V01 (seção 1).
- **`rig_v02.py`** — reaproveita de `rig.py`: pontos de controle base, bbox,
  máscara da boca, solver/avaliador TPS, interpolação de poses e movimento
  rígido de cabeça. Acrescenta:
  - Dois novos pontos de controle (**bochechas**, `cheek_L`/`cheek_R`),
    dentro da máscara da boca já existente (sem precisar expandi-la).
  - `POSES` sem `blink_full`: `blink_partial`, `gaze_shift_R` e `brow_up`
    reaproveitados literalmente da V01 (Jacobiano já comprovado limpo).
    `smile_discreet` recalibrado (ver 3.2).
  - `render_closed_eyes_overlay()` — fechamento total por **sobreposição de
    arte local**, não por warp (ver 3.1).
  - `crossfade()` — mistura linear de pixels entre dois quadros já
    renderizados, usada para ocluir/revelar progressivamente o fechamento
    total sem warp adicional.
- **`run_teste_A0_v02.py`**, **`run_teste_A1_v02.py`**, **`run_teste_A2_v02.py`**
  — análogos aos scripts da V01, com as verificações adicionais desta seção.

### 3.1 Fechamento total sem warp (a correção central)

Varredura de amplitude feita nesta sessão (ver `docs/` + histórico de
`scratchpad` da sessão) mostrou que o Jacobiano deste campo de deformação é
**sensível e não monotônico** com a amplitude do deslocamento da pálpebra
superior: por exemplo, com o par `(upper1, upper2) = (upper, upper+1)` e
`lower = -3`, o campo fica limpo (0 amostras não positivas) até
`upper ≈ 13,5`, **dobra** a partir de `14,0` (piora progressivamente até
`15,5`), aparece limpo de novo — de forma instável e não reprodutível como
"seguro" — exatamente em `16,0`, e volta a dobrar ainda pior em `16,5`
(mínimo -25,8). Redistribuir parte do deslocamento para a pálpebra inferior
(testado até `-10px`) não resolve: o fator limitante é sempre a pálpebra
superior. Ou seja: **não existe, nesta topologia de pontos de controle, uma
pose de warp seguramente mais fechada que a já existente `blink_partial`**
(14/15px, idêntica à V01, limpa com folga de 0,20–0,23 no determinante).

Por isso, o fechamento **total** (sem íris/pupila/esclera visíveis) não usa
warp: usa um recorte **local** da prega/cílio do estado "04 FECHADOS" de
EYE-V01, alinhado a COR-V01 por correspondência de 2 pontos-âncora por olho
(cantos externo/interno no eixo X; prega superior / fundo do cílio no eixo
Y — lidos visualmente sobre grades de coordenadas, mesma metodologia manual
já usada para os demais pontos de controle do rig) e composto com
`cv2.seamlessClone` (modo `NORMAL_CLONE`). Esse modo foi escolhido após
teste comparativo nesta sessão: um composite por máscara com feather simples
deixava um halo de cor visível (tom da prancha EYE-V01 é mais saturado que
COR-V01); `MIXED_CLONE` deixava vazar a cor azulada da íris por baixo do
traço; `NORMAL_CLONE` produziu resultado limpo, sem halo e sem vazamento —
benefício visual claro, conforme exigido antes de usar essa função.
A validação de que a sobreposição não extrapola a região do olho (nunca
nariz, testa, cabelo ou resto do rosto) foi feita **por máscara**, não por
Jacobiano (que não se aplica a composição por alpha sem warp) — ver
seção 4.3.

O estado **"quase fechado"** intermediário não é uma pose geométrica nova:
é um `crossfade` (mistura linear de pixels) entre o quadro já renderizado em
`blink_partial` e o quadro com a sobreposição de fechamento total, em
alpha ≈ 0,55. Por construção (mistura linear de pixels já renderizados),
não pode dobrar a malha — coerente com a instrução de não tratar essa
expressão como um estado prolongado nem exagerar o warp para alcançá-la.

### 3.2 Sorriso recalibrado

Tomando EXPR-V02 como guia geométrico (nunca fonte de pixel):

- Cantos da boca: elevação mais vertical que horizontal (antes
  `(-17,6,-19,8)`, agora `(-10,-20)` em amplitude final) — menos "esticado".
- Bochechas (`cheek_L`/`cheek_R`, novos): leve elevação (`(∓2,-6)`),
  resposta discreta visível acima do bigode.
- Bigode: amplitude **reduzida à metade** da V01 (`(-2,2,-3,3)` vs.
  `(-4,4,-6,6)`) — "bigode amortecido", conforme pedido.
- Resposta leve do olho inferior mantida (`(0,-3)`), levemente reduzida.
- Verificado por Jacobiano: 0 amostras não positivas nas regiões de olhos e
  de boca (determinante mínimo 0,975 e 0,758, respectivamente).

## 4. Resultados A0 V02 (gate estático)

Script: `scripts/mobilidade_facial/run_teste_A0_v02.py`. Saída:
`animation/teste_mobilidade_facial_v02/A0/` (local, ignorado pelo Git).

### 4.1 Jacobiano (todas as poses de warp efetivamente usadas + interpoladas)

Verificado não só nas poses-chave, mas em 5 passos de interpolação
(`alpha` 0/0,25/0,5/0,75/1, com a mesma curva de suavização do timeline
real) entre `neutral` e cada uma de `blink_partial`, `gaze_shift_R`,
`brow_up`, `smile_discreet`, nas regiões retangulares centrais (antes do
feather) de olhos e boca: **0 falhas em todas as combinações** (20 checagens
de pose×alpha × 2 regiões = 40 verificações, todas com determinante > 0).

### 4.2 Preservação de repouso fora da máscara

Para cada pose de warp, diferença máxima contra COR-V01 fora da máscara
combinada: 0 (neutral), e valores de poucos níveis (0–255) para as demais —
mesma ordem de grandeza da V01, sem surpresas.

### 4.3 Validação da sobreposição de fechamento (sem Jacobiano — por máscara)

A área realmente alterada pela sobreposição foi calculada diretamente dos
parâmetros do próprio remendo (posição/tamanho + 20px de folga) e comparada
contra o restante da imagem: **0 de diferença fora dessa área real**, em
qualquer canal, confirmando que a sobreposição nunca atinge nariz, testa,
cabelo ou o restante do rosto.

### 4.4 Resultado do gate

`gate_A0_aprovado: true` (0 falhas de Jacobiano + 0 vazamento da
sobreposição fora de sua área real). **A0 passou** — avançou-se para A1.

### 4.5 Comparativo direto V01 vs. V02 na piscada

`comparativo_V01_vs_V02_piscada.png`: COR-V01 | V01 `blink_full` (mostra a
dobra visível no olho esquerdo-tela, o mesmo ponto apontado pelo ChatGPT) |
V02 `blink_closed` (fechamento limpo, sem distorção de íris, sem
sobrancelha involuntária, sem linhas duplicadas). Diferença visual nítida
entre as duas versões.

## 5. Resultados A1 V02 (vídeo)

Script: `scripts/mobilidade_facial/run_teste_A1_v02.py`. Saída:
`animation/teste_mobilidade_facial_v02/A1/` (local).

- 84 quadros, 1280×720, 24fps, 3,5s (idêntico à V01 para permitir
  comparação direta), sem áudio, fundo neutro, câmera estática.
- Sequência: repouso → piscada (`blink_partial` entrando/saindo + ~2 quadros
  de fechamento real via sobreposição, com crossfade de entrada/saída, sem
  manter "quase fechado" como expressão prolongada) → repouso → olhar leve →
  repouso → sobrancelha → repouso → sorriso discreto → repouso. Movimento
  rígido sutil de cabeça (máx. medido 1,13°/2,0px) entre ~1,35–1,9s, mais um
  balanço contínuo muito discreto (±0,25°) — sem nenhuma distorção 2D
  simulando rotação 3D.
- `teste_A1_V02_mobilidade.mp4` confirmado via `ffprobe`: h264, 1280×720,
  24fps, 3,500s de duração.
- `isolamento_do_warp` (mesma metodologia da V01, medido na resolução de
  trabalho, antes da sobreposição e do movimento de cabeça): **máximo 4/255**
  em todos os 84 quadros — idêntico ao melhor resultado da V01.
- **Jacobiano quadro a quadro** (não só nas poses-chave, mas em todos os 84
  quadros efetivamente renderizados pela interpolação real do timeline):
  **0 quadros com falha**.
- Quadros-chave extraídos: `neutro`, `piscada_parcial`, `piscada_fechada`,
  `olhar`, `sobrancelhas`, `sorriso`; `contact_sheet_A1_V02.png` (12 quadros,
  com timecode); todos os quadros de 0,50–0,80s (janela da piscada)
  exportados individualmente em `A1/transicao_piscada/`.

## 6. Resultados A2 V02 (auditoria técnica)

Script: `scripts/mobilidade_facial/run_teste_A2_v02.py`. Saída:
`animation/teste_mobilidade_facial_v02/A2_V02_relatorio_tecnico.json`.

- **Preservação de região estática**: diferença máxima 4/255 (média
  2,75/255) contra uma referência reconstruída com a mesma ordem de
  operações do pipeline real (crossfade → movimento rígido → redimensionar/
  preencher), excluindo tanto a máscara de warp quanto a área real da
  sobreposição de fechamento. (Uma primeira versão desta verificação, que
  rotacionava **depois** de já ter reduzido para 720p — ordem diferente do
  pipeline real — reportava até 75/255 de ruído de reamostragem na
  silhueta do cabelo; corrigida para refazer a rotação na resolução de
  trabalho antes de reduzir, como o pipeline real faz.)
- **Tremulação fora da máscara**: máximo 5/255 entre quadros consecutivos.
- **Movimento dentro da máscara**: média 2,09/255, máximo 6,59/255 por
  transição — confirma movimento real, não vetor vazio.
- **Jacobiano**: 0 quadros com falha em 84/84 (reaproveitado do A1, medido
  quadro a quadro).
- **Desempenho medido** (apenas a etapa de análise A2: leitura + diffs de 84
  quadros + reconstrução de 84 referências): ~16,4s, CPU usuário ~17,9s/
  sistema ~2,1s, pico de memória ~504MB.
- **Desempenho da renderização A1** (`a1_v02_report.json`): 165,3s no total
  para 84 quadros (média 1,94s/quadro, máximo 3,11s/quadro) — mais lento que
  a V01 (72,1s) porque cada quadro agora também calcula e registra o
  Jacobiano completo da pose (auditoria embutida, não necessária numa
  renderização de produção final).
- **Custo adicional**: R$ 0. Dependências: as mesmas já instaladas
  (numpy, opencv-python core, Pillow, psutil, FFmpeg externo) — nenhuma
  instalação nova, `scipy` segue não instalado.

## 7. Comparação V01 × V02 (resumo objetivo)

| Aspecto | V01 | V02 |
|---|---|---|
| Piscada completa | `blink_full` por warp; Jacobiano com 463 amostras ≤0 (dobra real, reproduzida nesta sessão) | fechamento total por sobreposição de arte local (EYE-V01) + crossfade; 0 warp na região no fechamento total |
| Jacobiano (todas as poses de warp, todos os quadros) | não verificado na época (só diff fora da máscara) | 0 falhas em 84/84 quadros + checagem por interpolação em A0 |
| Sorriso | cantos puxados mais horizontalmente; bigode com amplitude cheia | cantos mais verticais, resposta de bochecha, bigode amortecido (metade da amplitude) |
| Isolamento do warp fora da máscara | máx. 4/255 | máx. 4/255 (igual) |
| Resolução/fps/duração | 1280×720, 24fps, 3,5s | idênticos (comparação direta) |
| Custo adicional | R$ 0 | R$ 0 |

Falhas remanescentes **não resolvidas** nesta V02: o fechamento total
depende de uma prancha de arte adicional (EYE-V01) em vez de ser obtido
puramente por parâmetros de warp — isso é uma escolha deliberada (mais
seguro), não uma limitação escondida. Não foi possível, dentro desta
topologia de pontos de controle, encontrar uma pose de warp "quase fechada"
mais profunda que `blink_partial` com Jacobiano seguro (seção 3.1) — ou
seja, o espaço de warp "seguro" para esse rig é mais estreito do que a V01
presumia.

## 8. Confirmações de segurança/versionamento

- Pacote original de 21 itens (`INDICE_ASSETS.json`, `MANIFESTO_SHA256.txt`)
  **intacto**, não sobrescrito; nova referência registrada apenas em
  `references/private/filipe/INDICE_SUPLEMENTAR_V02.json` (novo, também
  ignorado).
- Nenhum resultado audiovisual (quadros, vídeo, contact sheet, comparativos)
  foi ou será versionado/publicado — tudo sob `animation/`, protegido por
  `.gitignore` (`/animation/*`), confirmado via `git status --short` e
  `git check-ignore -v` antes do commit desta etapa.
- `scipy` **não foi instalado**. Nenhuma outra instalação, serviço pago ou
  vídeo generativo foi usado.
- Teste B (articulação/visemas), Teste C (sincronização vocal), animação de
  outros personagens, storyboard definitivo e prova de conceito **não
  foram iniciados**.
- Trecho candidato a Teste C (11,9–19s) permanece hipótese sem validação
  auditiva humana.

## 9. Limitações e próximos passos recomendados

1. **Pendente de avaliação artística**: ChatGPT e Silas precisam avaliar
   `teste_A1_V02_mobilidade.mp4`, os comparativos de A0 V02 e o contact
   sheet antes de qualquer nova etapa.
2. Se o fechamento por sobreposição de arte for aprovado, ele passa a ser o
   método de referência para piscadas completas nos próximos testes — não é
   necessário (nem recomendado, pela auditoria de Jacobiano) tentar
   substituí-lo por mais warp.
3. `scipy` continua não sendo necessário para esta rota; permanece como
   alternativa a avaliar apenas se uma limitação concreta futura o exigir.
4. Recuperação do ZIP original da auditoria V04
   (`PROMPT_AUDITORIA_ESTRUTURAL_V04.md` + manifesto de 8 itens) segue
   pendente e separada desta V02 (não localizado neste ambiente).
5. Testes B/C continuam fora do escopo autorizado até nova decisão expressa.

## 10. Aprovação

Implementação e medições acima refletem exatamente o que foi executado.
**Aprovação artística final desta V02 está pendente** de avaliação de
ChatGPT e aprovação expressa de Silas antes de qualquer novo estágio.
