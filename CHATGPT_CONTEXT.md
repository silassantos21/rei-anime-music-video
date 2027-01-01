# Contexto Consolidado para Direção Artística (ChatGPT)

Este documento consolida a auditoria técnica inicial, os testes A V01/V02 e a mudança estratégica e a aprovação do primeiro teste Flow P03-A em 01/01/2027.
Leitura recomendada em conjunto com `docs/RELATORIO_ETAPA_01_CHATGPT.md`,
`docs/AUDITORIA_TECNICA_MOBILIDADE_FACIAL.md`,
`docs/RELATORIO_TESTE_A_MOBILIDADE_FACIAL.md`,
`docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md` (relatórios completos) e
`DECISIONS.md` (decisões aprovadas REI-D-001 a REI-D-029).

## Estratégia vigente — produção híbrida cinematográfica (01/01/2027)

**REI-D-028 — aprovada expressamente por Silas.** A prioridade deixa de ser desenvolver um rig facial próprio e passa a ser produzir uma prova de conceito cinematográfica de 15–20s, com direção artística e quadros-chave controlados, animação por planos no Google Flow como primeiro experimento gratuito e montagem/correções locais pelo Claude. Ver `docs/PLANO_PROVA_CONCEITO_FLOW.md`. A animação integral, serviços pagos e novas instalações não estão autorizados.

- Testes A V01/V02: viabilidade computacional comprovada (R$ 0), mas sem aprovação artística. Na V02, 0 falhas de Jacobiano nos 84 quadros e fechamento real, porém a transição por crossfade produz aparência fantasmagórica/contração indevida das sobrancelhas; sorriso ainda artificial. Preservar código, resultados e relatórios como histórico, não repetir V03 automaticamente.
- Testes B/C suspensos para reavaliação após a amostra cinematográfica. Sincronização labial e instrumental permanecem critérios obrigatórios, não resolvidos.
- Referências aprovadas de Filipe (SK-V04, ANIME-V02, COR-V01, BODY-V01, MODEL-V01, FACE-V01, EXPR-V02, VIS-V02, EYE-V01) continuam válidas; KF01-V03 foi aprovada como quadro-chave cinematográfico, não substitui as pranchas oficiais. Cenário original, figurino e narrativa híbrida permanecem.
- **REI-D-029:** KF01-V03 e P03-A aprovados por Silas. Flow Veo 3.1 Lite, Frames, 8s, 720p, 24 fps, 16:9, x1; 10 créditos indicados, sem custo financeiro adicional informado. Primeira tentativa falhou no áudio (reembolso anunciado, não confirmado); segunda bem-sucedida após ajuste. Avaliação artística qualitativa 8,2/10; movimento corporal limitado e sombra rígida, pequenas variações faciais, partículas. Próximo: planejar P03-B expressivo, aprovar KF02-V01 e envio antes de gerar. Relatório e proposta: `docs/RELATORIO_P03A_PLANO_P03B_FLOW.md`. P03-B não valida canto.
- Não enviar fotos reais, clipe, áudio, letra, pranchas privadas ou derivados ao serviço sem autorização específica de Silas para os arquivos selecionados. Upload de arte derivada aprovada será feito de forma consciente; não publicar material privado em GitHub. Não criar/reproduzir música com o modelo; geração visual muda ou descarte de toda faixa gerada, montagem local com áudio original fornecido.
- Meta inicial: 3 planos de aproximadamente 6s (18s total), em 720p para avaliar o modelo gratuito; Full HD é meta posterior, sem confundir upscale com melhoria de detalhe. Custo adicional R$ 0; validar saldo e custo antes de cada geração, interromper se exigir pagamento.
- Referências externas Dandadan, Super Crooks, Cowboy Bebop e Berserk são parâmetros de qualidade/dinamismo, não modelos de reprodução de arte, músicas ou cenas. Não copiar elementos distintivos. P03-A executado e aprovado; P03-B ainda não executado.

## O que já está decidido (não reabrir sem aprovação de Silas)

- Estilo: anime 2D semirrealista, personagens adultos reconhecíveis,
  proporções naturais, acabamento cinematográfico (alternativa B de alto contraste aprovada no quadro e testada em P03-A; consistência sob intensidade ainda pendente).
- Narrativa híbrida: performance musical (~75% preliminar) + narrativa
  simbólica (~25% preliminar, não rígida) — REI-D-001/006.
- Conceito: "o invisível se torna visível" — REI-D-005.
- Simbolismo possível: coroa, silhueta de Cristo, fogo/luz, véu rasgado,
  tremor da terra, túmulo vazio, pedra removida — a usar pontualmente,
  sem exageros (REI-D-003).
- Cenário: versão animada do próprio ambiente do clipe original, sem
  substituição por paisagens fantasiosas (REI-D-006).
- Identidade dos músicos deve ser preservada e reconhecível (REI-D-004) —
  Filipe em desenvolvimento, demais músicos pendentes.

## Dados técnicos confirmados do vídeo original

- Duração: 267,633s (4min 27,63s). Resolução 1920×1080. ~23,976 fps.
- 139 mudanças de plano detectadas (ritmo de corte médio ≈ 1 a cada 1,9s —
  edição rápida, típica de clipe musical).
- Cenário: salão único de estilo clássico/vintage, portas/janelas de vidro
  com luz natural quente, piso de madeira escuro, piano de cauda, cortinas
  brancas translúcidas.
- Instrumentos visíveis: piano de cauda, guitarra elétrica semi-acústica,
  violão.
- Paleta predominante: tons terrosos, dourado, bege e preto.
- Detalhe completo em `docs/INVENTARIO_VISUAL.md`.

## Estrutura musical — o que é medido vs. o que é hipótese

**Medido:** há uma única seção (170,3s–202,7s) onde a energia sonora E o
ritmo de corte caem simultaneamente. A transcrição Whisper (complementação
desta etapa) acrescentou um dado novo: dentro dessa mesma janela, o canto
retorna por volta de 184,3s com conteúdo foneticamente compatível com a
ponte ("vejo fogo", "suas mãos", "coroado como rei"). **Isso corrige a
hipótese anterior:** a ponte parece começar dentro do segmento S06
(170,3–202,7s), não apenas em S07 como havia sido sugerido na primeira
passagem.

**Novo achado (complementação):** dois intervalos — 95,1–104,4s e
169,3–184,3s — têm sinal cruzado (energia medida + ausência de voz
reconhecida pelo Whisper) de serem **interlúdios instrumentais** não
descritos explicitamente na estrutura de 8 blocos do briefing original.
Pendente de confirmação auditiva sobre qual instrumento predomina neles.

**Hipótese não confirmada:** o mapeamento fino de cada trecho da letra a um
timecode específico (ver tabela completa e janelas priorizadas de audição
em `docs/MAPA_MUSICAL_PRELIMINAR.md` e `docs/MAPA_MUSICAL.json`). BPM:
dois métodos algorítmicos independentes convergem para a mesma ambiguidade
~58 BPM (fundamental) / ~117–120 BPM (dobro) — ainda sem confirmação
auditiva, não usar como referência firme para sincronização.

**As duas variações de letra ("Do"/"No sepulcro"; "nosso Deus"/"o nosso
Deus") permanecem NÃO resolvidas** — a transcrição automática não teve
fidelidade suficiente nesses trechos específicos. Janelas recomendadas
para audição: 50–54s, 124–128s, 68–95s, 140–169s (prioridade alta) e
249–265s (prioridade alta).

## Auditoria facial de Filipe Marques (REI-CH-001) — referência estrutural

Auditoria concluída sobre 5 fotos de referência e as 3 versões de sketch já
reprovadas por Silas (V01–V03). Detalhe completo em
`docs/AUDITORIA_FACIAL_FILIPE.md` e `docs/GUIA_ESTRUTURAL_FILIPE.md`.

- **Referência frontal principal recomendada: a foto frontal com olhar
  direto e iluminação uniforme** (não a que o pacote original sugeria como
  prioritária) — pela própria condição de qualidade/perspectiva do pacote,
  a foto em ângulo 3/4 com luz lateral forte ficou como referência
  complementar, não principal.
- Refinamento posterior do ChatGPT: preservar o contorno natural específico do bigode, sem classificá-lo como ferradura nem aumentar densidade. Usar as fotos e não a descrição textual como prioridade.
- Outros desvios identificados nas versões reprovadas: excesso de textura
  fotorrealista, nariz/mandíbula idealizados, olhar mais suave que o
  observado, cabelo com brilho de renderização 3D.
- `docs/PROMPT_FILIPE_SKETCH_V04.md` é o registro histórico do prompt auxiliar da auditoria; a V04 foi gerada e aprovada com os ajustes da direção artística.
- Nenhuma identificação biométrica ou reconhecimento facial automatizado foi
  usado; as únicas ferramentas foram OpenCV com Haar cascades já incluídas
  no ambiente (sem instalação adicional).

## Teste A de mobilidade facial — executado (01/01/2027)

Silas autorizou a execução do Teste A (incluindo a etapa preliminar A0),
após avaliação conjunta com ChatGPT da auditoria técnica prévia
(REI-D-026). Relatório completo em
`docs/RELATORIO_TESTE_A_MOBILIDADE_FACIAL.md`. Resumo para avaliação:

- Rig 2D por pontos de controle implementado (`scripts/mobilidade_facial/`):
  deformação local por RBF em numpy (sem scipy) + `cv2.remap`, restrita por
  máscaras a duas regiões (olhos/sobrancelhas e boca/bigode/mustache);
  COR-V01 como única base de textura; EXPR-V01/V02 e VIS-V01/V02 usadas só
  como referência geométrica.
- **A0:** poses estáticas (piscada, sorriso discreto, sobrancelhas) geradas
  e comparadas lado a lado com COR-V01. Identidade preservada fora da
  máscara (medido: diferença máxima 4/255 em todos os casos).
- **Achado técnico relevante (corrigido na V02 — ver abaixo):** a piscada
  "quase fechada" da V01 (~20-22px de deslocamento da pálpebra superior) foi
  inicialmente relatada como o "limite técnico seguro". Uma auditoria
  independente do ChatGPT sobre o próprio campo de deformação mostrou que
  essa amplitude **na verdade dobra a malha** (determinante Jacobiano ≤ 0 em
  463 amostras, mínimo -4,92) — reproduzido exatamente pelo Claude na V02.
  Essa conclusão de "quase fechada é segura" **não deve mais ser repetida**;
  foi corrigida no Teste A V02.
- **A1:** vídeo mudo de 3,5s/1280×720/24fps produzido localmente (repouso,
  piscada, olhar sutil, sobrancelhas, sorriso discreto, pequeno movimento
  rígido de cabeça). Não publicado — apenas local, protegido por
  `.gitignore`.
- **A2:** confirmado por medição (não opinião) que a deformação nunca vaza
  para fora da máscara de ativação (máx. 4/255 em todos os 84 quadros);
  tempo total de renderização 72s; custo adicional R$ 0; nenhuma instalação
  nova (`psutil`, usado para medir desempenho, já estava presente no
  ambiente).
- `scipy` segue não instalado — a rota sem ele se mostrou suficiente para o
  Teste A.
- Nenhum avanço para o Teste B foi feito. V01 reprovada artisticamente; ver V02 e decisão REI-D-028.

## Teste A V02 de mobilidade facial — executado (01/01/2027)

Após avaliação de ChatGPT/Silas sobre a V01 (viabilidade computacional
aprovada; **aprovação artística negada** — piscada com dobra visível em um
olho, sorriso lido como deformação digital), Silas aprovou a prancha
complementar **REI-CH-001-EYE-V01** (quatro estados oculares: abertos,
parciais, quase fechados, fechados) e autorizou o Teste A V02 (REI-D-027).
Relatório completo em `docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md`.

- **Diagnóstico confirmado:** uma auditoria de Jacobiano do campo de
  deformação (reproduzindo exatamente o achado do ChatGPT) provou que a
  piscada "quase fechada" da V01 dobrava a malha (463 amostras com
  determinante ≤ 0, mínimo -4,92). Varredura de amplitude mostrou que esse
  Jacobiano é sensível e não monótono, e que **não existe, nesta topologia
  de pontos de controle, um warp seguro mais fechado que o já usado em
  `blink_partial`** — o espaço de warp seguro é mais estreito do que a V01
  presumia.
- **Correção:** o fechamento total agora usa um recorte **local** da
  pálpebra fechada de EYE-V01 (só a prega/cílio, nunca o olho ou o rosto
  inteiro), alinhado a COR-V01 por correspondência de 2 pontos-âncora por
  olho e composto com `cv2.seamlessClone` (`NORMAL_CLONE`, escolhido após
  comparação visual — único modo sem halo de cor nem vazamento da íris).
  Validado por máscara (0 vazamento fora da área real do remendo); o teste
  de Jacobiano não se aplica a essa composição por alpha (sem warp).
  Resultado: fechamento **real**, não mais "quase fechado".
- Sorriso recalibrado com EXPR-V02 como guia: elevação mais vertical dos
  cantos, nova resposta de bochechas, bigode com metade da amplitude
  anterior ("amortecido").
- Jacobiano verificado em **todos os 84 quadros** do vídeo (não só nas
  poses-chave) e em poses interpoladas em A0: 0 falhas em toda a V02.
  Isolamento do warp fora da máscara: máx. 4/255 (igual à V01).
- Mesma duração/resolução/fps da V01 (3,5s, 1280×720, 24fps) para
  comparação direta. Custo adicional R$ 0; nenhuma instalação nova
  (`scipy` segue não instalado).
- Nenhum avanço para B ou C. Parecer artístico posterior: a V02 não foi aprovada; ver REI-D-028. A rota foi suspensa, não descartada.

## Design do personagem Filipe — estado atual (31/12/2026)

- SK-V01, SK-V02 e SK-V03: reprovados, somente referência negativa.
- **REI-CH-001-SK-V04:** retrato estrutural frontal em grafite, criado a partir das fotos reais e aprovado expressamente por Silas; referência facial principal e permanente (REI-D-011).
- ANIME-V01: estilização monocromática direta da V04. Silas gostou, mas solicitou suavizar linhas que envelheciam o rosto.
- **REI-CH-001-ANIME-V02:** refinamento monocromático com redução das linhas de testa, olhos e bochechas. Aprovado expressamente por Silas como base de colorização (REI-D-012).
- REI-CH-001-COR-V01: gerado por edição direta da ANIME-V02, com V04 como referência estrutural e ref_02/ref_05 para cores. Pele morena de tom quente, cabelo/bigode/sobrancelhas castanho muito escuro, íris castanhas e lábios discretos; **paleta aprovada por Silas (REI-D-014)**. A aparência sob luz do cenário ainda será testada. Não usar versões anteriores reprovadas como referência.
- Pacote privado de transferência preparado e verificado (REI-D-025): 10 PNGs, cinco fotos e três quadros do clipe, índice, manifesto SHA-256, instruções e prompt. Importação concluída e integridade reconferida pelo Claude (21/21 itens, caminho correto `references/private/filipe/`). Nenhuma imagem foi enviada ao GitHub público. Preservar referências e imagens derivadas no diretório protegido por .gitignore.
- **REI-CH-001-BODY-V01:** primeira figura frontal de corpo inteiro, gerada usando COR-V01 como referência direta de identidade e quadros do clipe (~18s e ~185s) como referência de figurino: jaqueta clara aberta, camisa preta, calça escura, botas pretas, colares discretos. Pose neutra; aprovada expressamente por Silas como referência de corpo e figurino (REI-D-015).
- **REI-CH-001-MODEL-V01:** prancha de quatro vistas (frontal, três quartos, perfil e traseira), com COR-V01 como referência facial principal, BODY-V01 como referência de corpo/figurino e quadros do clipe como apoio de ângulo. A parte traseira do figurino é uma interpretação conservadora devido à ausência de quadro traseiro claro. Aprovada por Silas (REI-D-016); o perfil facial deve ser refinado na prancha dedicada para evitar queixo excessivamente anguloso.
- **REI-CH-001-FACE-V01:** prancha dedicada de cabeça/pescoço em cinco vistas (frontal, dois três-quartos e dois perfis), baseada diretamente em COR-V01 e SK-V04, foto real e quadros do clipe (~61,5s e ~148,5s). Priorizar o queixo moderado e arredondado, contorno do bigode, olhos e geometria da referência aprovada. Aprovada por Silas (REI-D-017). Observar em próximas derivações a projeção do queixo nos perfis e o volume capilar; a prancha não substitui COR-V01.

## Estudos de expressão e visemas aprovados; pendências de produção

- **REI-CH-001-EXPR-V01:** primeira prancha de seis expressões frontais: neutra, sorriso discreto, sorriso aberto, contemplação, canto suave e canto intenso. Referências diretas COR-V01 e FACE-V01; foto real sorrindo e quadros do clipe como apoio expressivo (close do sorriso ~22,5s). Preservar o sorriso próprio do Filipe, especialmente elevação das bochechas, olhos, contorno do bigode e boca/dentes naturais. Gerada após retomada autorizada (REI-D-018); revisão pontual autorizada em REI-D-019.
- **REI-CH-001-EXPR-V02:** revisão localizada solicitada para naturalizar discretamente os dentes do sorriso aberto e suavizar a contração interna das sobrancelhas no canto intenso, usando EXPR-V01 como base, COR-V01 e fotografias/quadros reais como apoio. Preservar as demais expressões e a identidade; aprovada por Silas em REI-D-020. A comparação quantitativa de pixels e visual indicou pequenas diferenças de renderização também nos quatro painéis não editados; se necessária preservação literal, os quatro originais permanecem na EXPR-V01, sem substituição.
- **REI-CH-001-VIS-V01:** primeira prancha técnica de 12 formas visuais de boca para canto em português brasileiro, com COR-V01, FACE-V01 e EXPR-V02 como referências e apoio de quadros reais. Enquadramento do nariz ao queixo para permitir leitura de lábios, dentes, língua, mandíbula e bigode. Agrupamento visual inicial, não é um mapeamento fonético completo ou padrão universal. Ver `docs/GUIA_VISEMAS_FILIPE.md`. Revisão localizada autorizada em REI-D-021: distinguir M/B/P de repouso e evidenciar a ponta da língua elevada para L.
- **REI-CH-001-VIS-V02:** revisão pontual de duas células de VIS-V01, usando COR-V01, FACE-V01 e EXPR-V02 como referências de identidade. As dez outras configurações devem ser preservadas. Após uma segunda edição localizada, o fechamento M/B/P ficou mais evidente e a língua elevada para L tornou-se legível. Comparação de pixels detectou pequenas diferenças também nos dez painéis não solicitados; preservar os dez originais de VIS-V01 para uso técnico se necessária igualdade literal e utilizar apenas os dois refinados de VIS-V02. Aprovada por Silas (REI-D-022); ainda não é rig nem alinhamento temporal. Usar os dez painéis originais de VIS-V01 e os dois refinados de VIS-V02 como base de produção.
- **Mapa de interpretação emocional:** proposta aprovada por Silas (REI-D-023): escala de intensidade 1–5 independente da emoção, cruzando letra, dinâmica vocal, instrumentação e observação do clipe. O mapa será preenchido e validado junto ao storyboard; nenhum timecode emocional foi aprovado ainda. Ver `docs/MAPA_INTERPRETACAO_EMOCIONAL.md`.
- **Teste de mobilidade facial:** auditoria prévia concluída; A V01/V02 executados e preservados. Ambos sem aprovação artística; V03, B e C suspensos pela REI-D-028. Rig experimental existe, não é pipeline definitivo. Animation sheet e demais músicos pendentes.
- Storyboard completo não iniciado; plano preliminar de teste P03-B documentado.
- Nenhuma identidade nominal dos músicos foi concluída (não é objetivo desta
  etapa).
- Nenhuma validação auditiva humana da letra contra a gravação foi feita —
  a transcrição automática é apoio, não substitui essa validação.
- Prova de conceito híbrida autorizada como experimento gratuito (REI-D-028); P03-A aprovado (REI-D-029); P03-B em planejamento, sem nova geração.

## Pontas em aberto que a direção artística pode ajudar a resolver

1. Confirmar fronteiras estrofe/refrão/ponte ouvindo a gravação nas janelas
   priorizadas, para validar/corrigir o mapa musical.
2. Validar as duas variações já presentes na transcrição ("Do"/"No sepulcro";
   "nosso Deus"/"o nosso Deus") contra o que é efetivamente cantado.
3. Confirmar se os dois intervalos candidatos a interlúdio instrumental
   são de fato passagens sem canto e qual instrumento predomina — pode ser
   um momento interessante para simbolismo visual sem letra.
4. Confirmar quais dos elementos simbólicos (REI-D-003) fazem mais sentido
   em cada seção, uma vez que as fronteiras estejam validadas.
5. Preparar a prova de conceito híbrida de 15–20s (REI-D-028), seguindo o plano Flow atualizado; P03-A aprovado, P03-B aguarda aprovação de cena e quadro-chave, demais planos e montagem pendentes.
6. Manter V04, ANIME-V02, COR-V01, BODY-V01, MODEL-V01 e FACE-V01 como
   referências oficiais. VIS-V02 aprovada. Para closes, prevalece COR-V01 e
   a geometria da V04.
7. ~~Avaliar o pipeline técnico recomendado na auditoria~~ — **avaliado e
   autorizado (REI-D-026)**; executado no Teste A sem necessidade de
   `scipy`.
8. Avaliar se o trecho hipotético proposto para o Teste C (bloco
   L-ABERTURA, ~11,9–19s) é adequado após audição humana, ou indicar outro.
9. ~~Decidir sobre a autorização do Teste A~~ — **autorizado e executado**
   (REI-D-026); resultado em `docs/RELATORIO_TESTE_A_MOBILIDADE_FACIAL.md`.
10. ~~Avaliar o resultado do Teste A V01~~ — avaliado; aprovação artística
    negada (piscada com dobra, sorriso digital); motivou o Teste A V02.
11. ~~Decidir sobre piscada "quase fechada" vs. camada artística dedicada~~ —
    decidido: prancha EYE-V01 aprovada e usada no Teste A V02; fechamento
    agora é real (REI-D-027).
12. Teste A V02 avaliado: viabilidade técnica aprovada, resultado artístico não aprovado. REI-D-028 suspende V03/B/C e prioriza a amostra cinematográfica.

## Auditoria técnica prévia de mobilidade facial — concluída (31/12/2026)

Relatório completo em `docs/AUDITORIA_TECNICA_MOBILIDADE_FACIAL.md`.
Resumo para decisão:

- ~~Divergência de caminho~~ — **resolvida:** o pacote privado foi movido
  para `references/private/filipe/` (caminho documentado pelo próprio
  pacote), protegido pela regra `/references/private/` do `.gitignore`.
  Integridade reconferida após a mudança (21/21 hashes corretos).
  `references/original/filipe/` voltou a conter só o material original
  (fotos-fonte, sketches reprovados, análise auxiliar). Achado à parte: o
  prompt e o manifesto da auditoria V04 original parecem ter sido
  sobrescritos pela extração do ZIP privado (mesmo nome de arquivo), antes
  desta sessão; as imagens daquela auditoria continuam intactas.
- Integridade confirmada: 21/21 itens do manifesto conferem (SHA-256,
  dimensões e decodificação), sem ausências ou divergências.
- Ambiente real medido: Intel i7-1355U (10 núcleos/12 threads), 15,7 GB RAM,
  GPU NVIDIA MX550 2 GB VRAM confirmada, `opencv-python` sem módulos contrib
  (sem TPS nativo). Nenhuma instalação nova feita.
- Rota técnica avaliada como viável sem novas instalações: campo de
  deformação por RBF em numpy + `cv2.remap`/`cv2.seamlessClone`, usando
  COR-V01 como única base de textura e os painéis de expressão/visema
  apenas como referência geométrica (não como textura direta, por terem
  resolução por célula bem menor que COR-V01).
- `scipy` identificado como possível necessidade futura (gratuito, leve) só
  se a deformação manual for insuficiente — **não instalado**.
- Trecho de 6–8s para o Teste C ainda é hipótese (bloco L-ABERTURA,
  ~11,9–19s) — Claude não tem capacidade de ouvir áudio; aguarda validação
  humana de Silas/ChatGPT antes de confirmar.
- **Atualização (01/01/2027):** esta auditoria é histórica — o rig foi
  desde então implementado e o Teste A (V01 e V02) executado. Ver as seções
  "Teste A de mobilidade facial — executado" e "Teste A V02 de mobilidade
  facial — executado" acima para o estado atual; não tratar este parágrafo
  como descrição do estado presente.
