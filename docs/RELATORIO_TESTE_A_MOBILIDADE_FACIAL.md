# Relatório — Teste A de mobilidade facial (REI-CH-001, Filipe Marques)

Executado a pedido de Silas (aprovação expressa da execução do Teste A,
incluindo a etapa preliminar A0, registrada como REI-D-026 em
`DECISIONS.md`), após avaliação conjunta de Silas e ChatGPT da auditoria
técnica prévia (`docs/AUDITORIA_TECNICA_MOBILIDADE_FACIAL.md`).

**Nenhum material privado (imagens, quadros do rig, vídeo) foi publicado.**
Todas as saídas ficam em `animation/teste_mobilidade_facial/`, protegido por
`/animation/*` no `.gitignore` (apenas `.gitkeep`/`README.md` são versionados
nesse diretório). Apenas código (`scripts/mobilidade_facial/`) e este
relatório em texto foram commitados.

## 0. Recuperação dos documentos da auditoria V04 original (item pendente)

Foi verificada a raiz do projeto em busca do ZIP original da auditoria V04
(`find . -iname "*.zip"`): **nenhum arquivo ZIP foi encontrado** no diretório
do projeto. `PROMPT_AUDITORIA_ESTRUTURAL_V04.md` e o manifesto de 8 itens
daquela auditoria original permanecem ausentes (achado já registrado em
`docs/AUDITORIA_TECNICA_MOBILIDADE_FACIAL.md`, seção 0). **Pendência
registrada e não resolvida** — se Silas ainda tiver o ZIP original em outro
local, pode reenviá-lo para reimportação; não impede o Teste A, já que as
imagens daquela auditoria (fotos e sketches reprovados) continuam intactas e
documentadas em `docs/AUDITORIA_FACIAL_FILIPE.md`.

## 1. Resumo da implementação

Rig facial 2D por camadas implementado em `scripts/mobilidade_facial/`:

- **`rig.py`** — pontos de controle (lidos visualmente sobre uma grade de
  coordenadas sobreposta a COR-V01, sem detecção biométrica automatizada),
  poses (dicionários de deslocamento em pixels), Thin Plate Spline (TPS)
  escrita em numpy puro (sem scipy, conforme decidido na auditoria),
  aplicada como mapeamento inverso via `cv2.remap`, e composição por máscara
  com borda suavizada (feather) que restringe toda alteração a duas regiões
  (olhos/sobrancelhas e boca/bigode), preservando o restante do rosto
  (cabelo, orelhas, mandíbula, nariz) pixel a pixel.
- **`run_teste_A0.py`** — gera as 5 poses estáticas e os comparativos lado a
  lado.
- **`run_teste_A1.py`** — monta a linha do tempo de 3,5s/24fps, interpola
  poses com suavização (*smoothstep*) e aplica um pequeno movimento **rígido**
  de cabeça (rotação + translação da imagem inteira, sem distorcer a geometria
  facial), exporta os 84 quadros e monta o vídeo mudo via FFmpeg.
- **`run_teste_A2.py`** — mede, sem opinião artística, a preservação da
  região estática, ausência de tremulação indevida e desempenho.

COR-V01 foi usada como **única base de textura**. EXPR-V01/V02 e VIS-V01/V02
foram usadas **apenas como referência geométrica** (ângulos/proporções),
nunca como fonte de pixel — conforme recomendado na auditoria.

## 2. Resultado de A0 (validação estática preliminar)

Arquivos: `animation/teste_mobilidade_facial/A0/comparativo_*.png`,
`pose_*.png`, `a0_report.json`.

Poses testadas: neutra, piscada parcial, sorriso discreto, sobrancelhas.

- **Identidade preservada** em todas as poses aprovadas: mandíbula, queixo,
  nariz, contorno do bigode e linha do cabelo idênticos à base em todas elas
  (diferença medida fora da máscara de ativação: máximo 4/255, ver
  `a0_report.json` → `max_diff_outside_mask` — resíduo de suavização de
  borda, sem alteração estrutural perceptível).
- **Achado relevante (falha detectada e não ignorada, conforme pedido no
  plano):** a tentativa inicial de piscada **totalmente fechada** (pálpebra
  cobrindo 100% da íris) produziu dobra/duplicação da malha de deformação
  (espiral visível na íris) — ver testes em
  `scratchpad/blink_test_30.png`/`blink_test_26.png` durante o
  desenvolvimento. Isso confirma, na prática, a limitação já prevista na
  auditoria: "deformar uma textura não cria corretamente estruturas
  anatômicas ocultas". Testes empíricos (incrementos de 4px) encontraram o
  limite seguro em **~20-22px de deslocamento da pálpebra superior**, abaixo
  do qual não há dobra. **Correção aplicada:** `blink_full` foi recalibrada
  para esse limite seguro — produz uma piscada **quase fechada**, não 100%
  fechada. Fechamento total exigiria uma camada artística dedicada de
  pálpebra fechada (novo asset), **não autorizada nesta etapa** — fica como
  recomendação técnica para avaliação (seção 6).
- O sorriso discreto precisou de calibração de amplitude (testes em
  `scratchpad/tune_smile.py`): o deslocamento inicialmente proposto era
  visualmente quase imperceptível; a amplitude final (2,2× a inicial) produz
  um sorriso nítido e natural, compatível com o quadro geométrico de
  referência de EXPR-V02, sem dobras.
- **A0 não apresentou problemas de identidade não resolvidos** nas poses
  finais entregues — o teste avançou para A1 apenas depois dessa correção.

## 3. Resultado de A1 (animação de 3,5s)

Arquivo: `animation/teste_mobilidade_facial/A1/teste_A1_mobilidade.mp4`
(1280×720, 24fps, 84 quadros, sem áudio, fundo neutro branco, câmera
estática — confirmado via `ffprobe`).

Sequência: repouso → piscada (parcial → quase fechada → parcial) → repouso →
leve movimento do olhar → repouso → sobrancelhas → repouso → sorriso
discreto → repouso, com um pequeno movimento rígido de cabeça (rotação
máxima medida: 1,13°; translação máxima: 2px) sobreposto a uma oscilação
contínua muito sutil (±0,25°) para reduzir a sensação de "boneco parado".
Quadros-chave individuais e contact sheet também entregues (seção 5).

## 4. Avaliação técnica de A2

Arquivo: `animation/teste_mobilidade_facial/A2_relatorio_tecnico.json`
(+ `A1/a1_report.json`, que contém a verificação de isolamento do warp).

- **Isolamento do warp (a métrica mais direta de preservação de
  identidade):** medido quadro a quadro, ANTES do movimento rígido de
  cabeça, comparando cada quadro contra COR-V01 fora da máscara de ativação
  — **máximo 4/255** em todos os 84 quadros (`a1_report.json` →
  `isolamento_do_warp`). Ou seja: fora das regiões de olhos/sobrancelhas e
  boca/bigode, o rosto nunca se altera, em nenhum quadro.
- **Movimento de cabeça:** como é rígido (mesma transformação aplicada à
  imagem inteira, sem distorcer a geometria facial), desloca de propósito o
  cabelo/fundo junto com o rosto nos quadros do trecho ~1,35–1,9s — isso é
  esperado e não é uma falha de identidade. O relatório `A2` mede esse
  deslocamento reconciliando-o explicitamente (campo
  `preservacao_regiao_estatica`), e documenta que o resíduo remanescente
  (até ~75/255, concentrado na borda cabelo/fundo) vem da própria
  metodologia de verificação (ordem de redimensionamento/rotação), não de
  vazamento do warp — que está separadamente confirmado em ≤4/255.
- **Movimento dentro da máscara:** confirma presença real de movimento nas
  regiões editadas (média geral 3,18/255 por transição de quadro, pico de
  11,76/255 nos instantes de transição mais rápida) — nenhuma pose "congela"
  por engano.
- **Desempenho medido:**
  - Renderização do A1 (84 quadros, 1280×720 final): **72,1s no total**
    (`a1_report.json`), média de 0,826s/quadro, pico de 1,25s/quadro — dentro
    da faixa estimada na auditoria ("poucos minutos").
  - Análise A2 (leitura + diffs dos 84 quadros): 12,4s, ~14,1s de CPU
    (usuário) + 5,9s (sistema), pico de memória ≈284 MB (medido com
    `psutil`/`tracemalloc`, ambos já presentes no ambiente — nenhuma
    instalação nova).
  - Nenhuma GPU foi usada (rota é 100% CPU/numpy/OpenCV, como previsto).
  - **Custo adicional: R$ 0.**

## 5. Arquivos produzidos (locais, privados, não publicados)

```
animation/teste_mobilidade_facial/
├── A0/
│   ├── pose_neutral.png, pose_blink_partial.png, pose_blink_full.png,
│   │   pose_smile_discreet.png, pose_brow_up.png
│   ├── comparativo_blink_partial.png, comparativo_blink_full.png,
│   │   comparativo_smile_discreet.png, comparativo_brow_up.png
│   └── a0_report.json
├── A1/
│   ├── frames/frame_0000.png … frame_0083.png (84 quadros)
│   ├── teste_A1_mobilidade.mp4
│   ├── contact_sheet_A1.png
│   ├── quadro_chave_neutro.png, _piscada.png, _olhar.png,
│   │   _sobrancelhas.png, _sorriso.png
│   └── a1_report.json
└── A2_relatorio_tecnico.json
```

Código-fonte (versionado, sem imagens):
`scripts/mobilidade_facial/rig.py`, `run_teste_A0.py`, `run_teste_A1.py`,
`run_teste_A2.py`. Parâmetros de deformação (pontos de controle, poses,
máscaras) estão em `rig.py`, como constantes documentadas — não há arquivo
de configuração separado.

## 6. Comparação com os critérios de aceitação (`docs/PLANO_TESTE_MOBILIDADE_FACIAL.md`)

| Critério | Situação medida/observada |
|---|---|
| 1. Identidade | Mandíbula, nariz, bigode, cabelo e olhos idênticos à base fora da máscara (máx. 4/255, medido). Silas ainda precisa confirmar reconhecimento visual — **não é uma medição que um script possa substituir**. |
| 2. Naturalidade | Sem tremulação/rasgos detectados pela análise automática; avaliação subjetiva de "naturalidade" cabe a ChatGPT/Silas assistindo ao vídeo. |
| 3. Articulação | Fora do escopo do Teste A (é objetivo do Teste B, visemas). |
| 4. Sincronização | Fora do escopo do Teste A (sem áudio, por definição do plano). |
| 5. Interpretação | Não aplicável ainda (mapa emocional não preenchido para este teste). |
| 6. Viabilidade | CPU/tempo/memória medidos (seção 4); R$ 0 de custo; rota 100% local. |
| 7. Revisão | Vídeo, comparativos e quadros entregues apenas por caminho local/privado; nenhuma publicação. |

## 7. Problemas encontrados e correções aplicadas durante o desenvolvimento

1. **Bug de coordenadas no remapeamento** (`cv2.remap` recebia coordenadas
   absolutas da imagem em vez de coordenadas locais ao recorte) — causava
   substituição de regiões inteiras por branco do fundo. Identificado e
   corrigido antes de qualquer entrega.
2. **Dobra da malha em piscada fechada** — ver seção 2. Corrigido limitando
   a amplitude ao limite seguro medido empiricamente; fechamento 100%
   permanece como limitação técnica documentada, não escondida.
3. **Duplicação de escala em `smile_discreet`** durante a integração com a
   linha do tempo do A1 (a pose já calibrada em `rig.py` estava sendo
   multiplicada de novo no script do A1) — identificada comparando o quadro
   isolado de A0 com o quadro equivalente de A1 e corrigida antes da entrega
   final.
4. **Falso alarme:** a boca "parecendo aberta" no quadro de sorriso em baixa
   resolução (1280×720) é o mesmo efeito visual já presente no quadro neutro
   na mesma resolução (sombra natural do lábio inferior) — não é um defeito
   introduzido pelo rig; confirmado comparando os dois quadros lado a lado.

## 8. Confirmações

- **Referências originais preservadas:** nenhuma imagem em
  `references/private/filipe/` ou `references/original/filipe/` foi
  sobrescrita, editada ou movida nesta etapa — apenas lida.
- **Nenhum material privado publicado:** `git status --short` antes do
  commit mostrou apenas arquivos de código/documentação (ver seção 9);
  `animation/`, `references/private/` e `references/original/` continuam
  fora do controle de versão (`git check-ignore` confirmado).

## 9. Limitações e próximos passos (recomendação técnica)

1. **Piscada 100% fechada** exige uma camada artística dedicada de pálpebra
   fechada (novo asset), não autorizada aqui — recomendo avaliar se isso é
   necessário para o Teste B/C ou se a piscada "quase fechada" obtida é
   artisticamente suficiente.
2. **`scipy` permanece não instalado.** A rota sem `scipy` (RBF manual em
   numpy) se mostrou viável e estável dentro dos limites de amplitude
   testados — não há evidência, até agora, de que `scipy` seja necessário.
   Mantenho a recomendação de só reconsiderar isso se o Teste B (articulação,
   amplitudes maiores na boca) mostrar necessidade.
3. **Trecho do Teste C** (bloco L-ABERTURA, ~11,9–19s) continua como
   hipótese não validada por audição humana — nenhuma mudança nesta etapa.
4. Recomendo que a avaliação de "naturalidade" e "identidade reconhecível"
   (critérios 1 e 2 do plano) seja feita assistindo ao vídeo e aos
   comparativos localmente — isso não pode ser substituído por métricas
   automáticas.

## 10. Aprovação pendente

Nenhum avanço para o Teste B foi feito. Aguardo avaliação de ChatGPT e
aprovação expressa de Silas sobre os resultados deste Teste A antes de
prosseguir.
