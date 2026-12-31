# Auditoria técnica prévia — mobilidade facial de Filipe Marques (REI-CH-001)

Auditoria técnica solicitada em `references/original/filipe/PROMPT_CLAUDE_AUDITORIA.md`,
antes do Teste A do plano aprovado em `docs/PLANO_TESTE_MOBILIDADE_FACIAL.md`
(REI-D-024/025). **Esta auditoria não executa animação, rig, renderização,
instalação ou download.** Documento somente texto, sem imagens, coordenadas
ou conteúdo privado reproduzido.

## 0. Divergência de caminho — resolvida (atualização posterior)

O pacote privado havia sido extraído em `references/original/filipe/`,
mesclado com o material de auditoria facial anterior. A pedido de Silas, os
sete itens do pacote (`approved/`, `source_photos/`, `source_frames/`,
`INDICE_ASSETS.json`, `LEIA_ME.md`, `PROMPT_CLAUDE_AUDITORIA.md`,
`MANIFESTO_SHA256.txt`) foram movidos para **`references/private/filipe/`**,
o caminho que os próprios documentos do pacote descrevem. `references/original/filipe/`
voltou a conter apenas o material original (fotos-fonte, sketches
reprovados V01–V03, análise auxiliar), não o pacote privado.

- Integridade reconferida após a mudança: **21/21 hashes do manifesto
  continuam corretos** no novo caminho (nenhuma corrupção pela movimentação).
- `git check-ignore` confirma que `references/private/filipe/` está protegida
  pela regra `/references/private/` já existente no `.gitignore`; `git
  ls-files` continua vazio para ambos os caminhos.
- `git status --short` não registrou nenhuma mudança — a movimentação
  ocorreu inteiramente entre diretórios já ignorados pelo Git.
- **Achado à parte, sem ação tomada:** ao conferir o conteúdo remanescente
  de `references/original/filipe/`, notei que o prompt da auditoria
  original (`PROMPT_AUDITORIA_ESTRUTURAL_V04.md`) e o manifesto de 8 itens
  daquela primeira auditoria não estão mais presentes — provavelmente
  sobrescritos pela extração do ZIP privado, antes desta sessão (o nome
  `MANIFESTO_SHA256.txt` colidia entre os dois pacotes). As imagens
  auditadas na ocasião (fotos e sketches reprovados) continuam intactas e
  já foram verificadas e documentadas em `docs/AUDITORIA_FACIAL_FILIPE.md`;
  apenas os dois arquivos de texto do pacote antigo se perderam. Não recriei
  esses arquivos por não terem sido solicitados.

## 1. Sincronização e estado do Git

- Repositório atualizado via fast-forward a partir de `origin/main`
  (nenhuma alteração local havia sido perdida; branch estava limpa antes do
  pull). HEAD local e remoto correspondem a `fde976f` no início desta
  tarefa.
- `references/original/` e `references/private/` **já constam no
  `.gitignore`** (a segunda entrada foi adicionada por outra sessão antes
  desta auditoria). Confirmado via `git check-ignore -v` em seis arquivos
  representativos do pacote (quatro aprovados, duas fotos/quadros) — todos
  retornaram a regra `/references/original/` como responsável pela proteção
  no caminho real em que estão.
- `git ls-files references/original/filipe` retornou vazio — nada desse
  diretório está rastreado.

## 2. Integridade do pacote (21 itens do manifesto)

Verificação feita por script Python local (hashlib, já disponível), sem
reproduzir conteúdo de imagem neste relatório.

- **SHA-256:** 21/21 itens do `MANIFESTO_SHA256.txt` conferem exatamente
  contra os arquivos reais (ajustando apenas o prefixo de caminho, por conta
  da divergência da seção 0). Nenhuma divergência, nenhuma ausência.
- **Decodificação e dimensões:** os 18 arquivos de imagem (10 PNGs
  aprovados + 5 fotos-fonte + 3 quadros do clipe) foram abertos e
  verificados com Pillow (`Image.verify()` + leitura de dimensões).
  Todos decodificam corretamente; todas as dimensões e tamanhos em bytes
  batem exatamente com `INDICE_ASSETS.json`. Nenhum arquivo corrompido ou
  incompleto.
- Nenhum recorte, edição ou conversão foi aplicado aos arquivos — apenas
  leitura para verificação.

## 3. Observações sobre as referências (visual, sem edição)

Leitura qualitativa, não biométrica, dos dez PNGs aprovados e dos três
quadros do clipe, para avaliar adequação ao teste de mobilidade:

- **COR-V01** é de fato a referência colorida de maior resolução e nitidez
  (1276×1233) — adequada como matriz de identidade para um close frontal.
- **SK-V04** (grafite, 1274×1234) mantém a mesma geometria de queixo,
  nariz e bigode de COR-V01; coerente como controle estrutural.
- **FACE-V01** (2172×724, cinco vistas lado a lado) tem resolução por vista
  bem menor (~434px de largura útil por vista) — suficiente para orientar
  ângulo e proporção geral, mas não para extrair textura de alta frequência
  (poros, fios individuais do bigode) sem ampliação, o que pode introduzir
  borrão se usada como fonte direta de textura em vez de COR-V01.
- **EXPR-V01/V02 e VIS-V01/V02** são grades (2×3 e 3×4); cada célula tem
  resolução ainda menor (ordem de 480×340 e 360×270 px). Comparando
  visualmente com os três quadros do clipe fornecidos (sorriso ~22,5s,
  perfis ~61,5s e ~148,5s): o contorno do bigode nos PNGs aprovados é fino
  e natural, compatível com os quadros reais — **não há o excesso de
  densidade "ferradura"** que havia nas versões V01–V03 reprovadas
  originalmente. A direção artística já havia corrigido isso (nota em
  `CHATGPT_CONTEXT.md`), e a observação visual aqui confirma a correção.
- Nos dois perfis do clipe (~61,5s e ~148,5s), a linha de mandíbula/queixo
  real tem leve angulação; em MODEL-V01/FACE-V01 o queixo está desenhado de
  forma moderada e arredondada, como já apontado em REI-D-016. Recomendo
  atenção redobrada a esse ponto especificamente nos quadros de perfil do
  Teste B/C, por ser o aspecto mais citado como risco de identidade nas
  decisões já registradas.
- **Risco técnico central identificado:** painéis de expressão/visema têm
  resolução por célula muito menor que COR-V01. Se o pipeline usar esses
  recortes como textura literal colada sobre a matriz COR-V01 (em vez de
  usá-los apenas como referência geométrica para deformar uma única base),
  o reamostragem para o tamanho de COR-V01 vai gerar diferença perceptível
  de nitidez entre a região animada (boca/olhos) e o resto do rosto —
  risco direto à "prioridade absoluta" de preservar identidade. Ver
  recomendação de pipeline na seção 5.

## 4. Ambiente técnico real (medido nesta sessão)

| Item | Valor medido |
|---|---|
| CPU | Intel Core i7-1355U (10 núcleos / 12 threads) |
| RAM | 15,7 GB |
| GPU dedicada | NVIDIA GeForce MX550, 2 GB VRAM (confirmado) |
| GPU integrada | Intel Iris Xe Graphics, até 2 GB compartilhados |
| Disco livre (unidade do projeto) | ≈363 GB |
| Python | 3.11.9 |
| numpy | 2.1.3 |
| opencv-python | 4.10.0 (build **sem** módulos contrib — `cv2.ximgproc` e `createThinPlateSplineShapeTransformer` **não disponíveis**) |
| Pillow | 11.0.0 |
| FFmpeg/FFprobe | 9.1 full build (com NVENC/CUDA — útil só para codificação final de vídeo, não para geração de imagem) |
| Blender | não instalado (confirmado; não instalado nesta auditoria) |
| Node.js/npm | presentes, não utilizados no projeto |

**Custo:** R$ 0 — nenhuma ferramenta nova foi instalada ou baixada nesta
auditoria.

## 5. Viabilidade da rota proposta (rig 2D por camadas, CPU)

**Confirmado como viável, com uma ressalva técnica relevante:** o
`opencv-python` instalado é o build "core", sem o módulo `ximgproc` (que
traria `createThinPlateSplineShapeTransformer`, a forma mais direta de
deformação suave por pontos de controle no OpenCV). Isso não inviabiliza a
rota, mas muda a implementação recomendada:

- **Com as ferramentas já instaladas (numpy + opencv-python core +
  Pillow):** é possível implementar deformação por *grade de controle*
  manualmente — calcular um campo de deslocamento via função de base radial
  (RBF) escrita em numpy puro (sem depender de `scipy`) e aplicar com
  `cv2.remap` (confirmado disponível). `cv2.seamlessClone` (confirmado
  disponível) ajuda a mesclar regiões editadas (boca, olhos) de volta à
  base sem costura visível. Isso é mais trabalho de código do que usar uma
  biblioteca pronta, mas tecnicamente viável sem instalar nada novo.
- **Alternativa, se a qualidade da rota acima for insuficiente:**
  `scipy` (interpolação RBF/thin-plate-spline pronta, bem testada) é uma
  biblioteca gratuita, leve (não depende de GPU) e amplamente usada —
  reduziria risco de artefatos de deformação (dobras, descontinuidades) em
  relação a uma implementação manual. **Não foi instalada nesta auditoria**;
  fica registrada como possível necessidade a autorizar separadamente se o
  Teste A mostrar qualidade insuficiente com a rota sem `scipy`.
- GPU: não é necessária para essa rota (toda a movimentação é
  geométrica/2D, não generativa). O NVENC da GPU pode acelerar apenas a
  etapa final de exportação de vídeo via FFmpeg, não a deformação de
  imagem.
- Blender não é necessário para os Testes A/B/C neste desenho (rig por
  camadas 2D simples); ficaria mais relevante apenas se uma rota de rig
  esqueletal 2D mais sofisticada (ex.: Live2D-like) fosse decidida no
  futuro — não é o caso aqui.

## 6. Pipeline técnico recomendado (proposta, não executada)

1. Usar **COR-V01 como única base de textura/identidade** para o close
   frontal (conforme já determinado pela direção artística). Não colar
   recortes de EXPR/VIS diretamente sobre ela.
2. Definir manualmente (uma vez, em cópia de trabalho) um pequeno conjunto
   de pontos de controle sobre COR-V01: contorno da mandíbula, lábios
   (externo/interno), pálpebras, sobrancelhas, narinas e contorno do
   bigode.
3. Usar os painéis aprovados (EXPR-V01/V02, VIS-V01/V02) **apenas como
   referência geométrica** (para onde cada ponto de controle deve se
   mover em cada pose-chave), não como fonte de pixel — isso evita o
   problema de resolução descrito na seção 3.
4. Implementar o deslocamento dos pontos de controle como campo RBF em
   numpy, aplicado com `cv2.remap` sobre a base COR-V01; usar máscaras para
   limitar a deformação às regiões pretendidas (boca, olhos, sobrancelhas,
   mandíbula) e preservar o resto do rosto fixo (cabelo, orelhas, contorno
   externo).
5. Interpolar entre poses-chave (repouso ↔ visema ↔ expressão) por
   combinação linear dos deslocamentos, com suavização temporal simples
   (ex.: easing) para evitar movimento mecânico.
6. Exportar sequência de quadros com Pillow/numpy e montar vídeo mudo com
   FFmpeg (já instalado) em 1280×720/24fps para o Teste A.

Esse pipeline não promete naturalidade antes do teste — é a rota mais
viável identificada com as ferramentas atuais, a ser validada no próprio
Teste A.

## 7. Estimativa de prazo/esforço e riscos

- **Esforço de implementação do pipeline base (pontos de controle + RBF +
  remap + máscaras):** estimativa de 1 a 2 sessões de desenvolvimento
  focado, antes mesmo de gerar o primeiro quadro de teste — é código novo,
  não um script de uma linha.
- **Processamento do Teste A (3–4s, 24fps = ~72–96 quadros):** tempo de
  CPU por quadro deve ficar na casa de dezenas a poucas centenas de
  milissegundos com numpy vetorizado nessa resolução — o teste completo
  deve rodar em poucos minutos de processamento, não horas. Esta é uma
  estimativa, não uma medição (nenhum quadro foi gerado nesta auditoria).
- **Riscos principais:**
  1. Deformação manual via RBF sem `scipy` pode produzir artefatos sutis
     (dobras, perda de suavidade) mais facilmente que uma implementação
     testada — mitigável limitando a amplitude de deformação por região.
  2. Mistura de resolução entre painéis de referência e COR-V01 (seção 3)
     — mitigada ao tratar os painéis como guia geométrico, não como textura.
  3. Preservação do bigode durante deformação da boca é historicamente o
     ponto mais citado nas decisões já aprovadas (REI-D-011, D-012, D-021)
     — requer máscara própria e cuidado extra de continuidade com o lábio
     superior.
  4. Qualquer tremulação/instabilidade de borda entre camadas (já previsto
     como critério de aceite no plano) é mais provável quanto maior a
     amplitude de movimento pedida — relevante para calibrar a ambição do
     Teste A antes do B/C.

## 8. Requisitos/instalações eventualmente necessários (não executados)

- `scipy` (gratuito, leve, sem custo) — **não instalado**; seria
  considerado apenas se o Teste A mostrar qualidade insuficiente com RBF
  manual em numpy. Requer autorização específica antes de instalar.
- Nenhuma outra instalação, modelo ou serviço foi identificado como
  necessário para os Testes A/B/C nesta rota.
- Nenhuma API paga ou serviço externo é necessário para a rota proposta.

## 9. Proposta de trecho para o Teste C (hipótese, não validada por audição)

Não tenho capacidade de ouvir o áudio — qualquer trecho abaixo é hipótese
baseada apenas nos dados já medidos/estimados em `docs/MAPA_MUSICAL.json`
e `docs/MAPA_MUSICAL_PRELIMINAR.md`, **não uma validação auditiva humana**.

- Candidato preliminar: janela do bloco **L-ABERTURA** (~11,9s–19s dentro
  do intervalo 11,9–29,7s já mapeado), por ser a primeira entrada vocal
  medida e ter correspondência fonética "média" já registrada com as
  primeiras linhas da letra.
- Esta proposta **não substitui** a escuta de Silas pedida no plano
  (`docs/PLANO_TESTE_MOBILIDADE_FACIAL.md`, pré-requisitos): o trecho final
  só deve ser confirmado após ele (ou o ChatGPT, se tiver acesso ao áudio)
  validar dinâmica vocal, emoção e pronúncia nesse intervalo.

## 10. Critérios de aceite

Nenhuma alteração aos critérios já registrados em
`docs/PLANO_TESTE_MOBILIDADE_FACIAL.md` (identidade, naturalidade,
articulação, sincronização, interpretação, viabilidade, revisão). Esta
auditoria não propõe novos critérios.

## 11. Decisões pendentes e ponto de parada recomendado

1. ~~Divergência de caminho (seção 0)~~ — **resolvida:** pacote movido para
   `references/private/filipe/`.
2. Confirmar se a rota de pipeline recomendada (seção 6) é aceitável antes
   de qualquer implementação.
3. Decidir, apenas se o Teste A mostrar necessidade, se `scipy` pode ser
   instalado (gratuito, sem custo, sem dependência de rede após instalação
   local via pip).
4. Confirmar ou substituir o trecho hipotético de Teste C (seção 9) após
   audição humana.
5. **Ponto de parada desta auditoria:** nenhum rig, máscara, deformação ou
   quadro foi gerado. Aguardo avaliação do ChatGPT e autorização expressa
   de Silas para iniciar o Teste A.
