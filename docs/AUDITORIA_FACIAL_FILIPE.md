# Auditoria Facial — Filipe Marques (REI-CH-001)

Auditoria estrutural das referências fotográficas e das três versões de
sketch já reprovadas por Silas (V01–V03), em preparação ao prompt de
geração V04. Este documento **não contém imagens, coordenadas faciais nem
material protegido** — apenas descrições e resultados gerais. As fotos e
sketches originais permanecem em `references/original/filipe/`, protegidos
pelo `.gitignore`.

## 0. Integridade dos arquivos

Os oito arquivos do pacote (`ref_01`–`ref_05`, `sketch_v01`–`sketch_v03`)
foram conferidos via SHA-256 contra `MANIFESTO_SHA256.txt`: **os oito
hashes calculados localmente conferem exatamente com os hashes do
manifesto.** Nenhum arquivo foi alterado. Confirmado também que o pacote
inteiro (incluindo o próprio manifesto e este prompt de auditoria) está
ignorado pelo Git (`git check-ignore` positivo para os dez arquivos de
`references/original/filipe/`) e que nenhum deles está rastreado
(`git ls-files` vazio para o caminho).

## 1. Auditoria das referências fotográficas (Tarefa 1)

Avaliação visual direta de cada foto — resolução, nitidez, iluminação,
ângulo, expressão e visibilidade dos traços.

| Arquivo | Resolução | Ângulo | Expressão | Observações | Utilidade estrutural |
|---|---|---|---|---|---|
| ref_01 | 348×274 (baixa) | Extremo — cabeça inclinada para trás/lado, olhar para cima | Contemplativa, olhos semicerrados | Rosto parcialmente oculto pelas mãos apoiadas no queixo; boa amostra de volume de cabelo e ambientação; iluminação quente direcional | **Baixa** para estrutura — apoio para cabelo/clima |
| ref_02 | 569×551 (média) | **Frontal, olhar direto à câmera** | Neutra/falando, boca levemente aberta | Iluminação uniforme e difusa (indoor), ambos os olhos visíveis e simétricos, boa nitidez para a resolução | **Alta** — melhor referência estrutural frontal disponível |
| ref_03 | 367×462 (baixa) | Quase frontal | Extrema — cantando/projetando a voz, boca bem aberta | Leve desfoque de movimento/compressão; cenário com iluminação e arquitetura compatíveis com o vídeo original (possível frame do próprio clipe) | **Média** — útil só para estudo de abertura de boca ao cantar, não para estrutura neutra |
| ref_04 | 381×377 (baixa) | 3/4, cabeça virada e inclinada | Extrema — sorriso aberto, dentes à mostra | Ambiente externo (carro), luz natural forte, leve suavização por compressão | **Média-baixa** — útil só para expressão de sorriso, não para estrutura neutra |
| ref_05 | 733×689 (maior contagem de pixels, mas recorte circular com vinheta) | 3/4, não totalmente frontal | Neutra/séria | Luz lateral forte (um lado do rosto em sombra parcial), corte circular esconde parte do queixo/mandíbula | **Média-alta** — boa para cabelo/sobrancelha/têmpora, mas não ideal isolada como referência frontal |

**Sobre a referência principal:** o pacote recebido já indicava ref_05 como
prioritária "condicionada à qualidade e perspectiva", com ref_02 como
alternativa importante. Avaliando essa condição: ref_05 está em ângulo 3/4
(não frontal puro), tem iluminação lateral que cria assimetria de sombra, e
o recorte circular oculta parte do queixo. ref_02 é genuinamente frontal,
com os dois olhos visíveis e simetricamente iluminados, e foi a única
imagem em que a leitura auxiliar por OpenCV detectou os dois olhos com
sucesso (ver seção 2).

**Recomendação (observação técnica, decisão final de Silas):** usar
**ref_02 como referência frontal principal** e **ref_05 como referência
complementar de ângulo 3/4 e cabelo/têmporas**, invertendo a prioridade
sugerida inicialmente, pela própria condição de qualidade/perspectiva já
prevista no pacote. ref_01, ref_03 e ref_04 servem como apoio para cabelo,
ambientação e expressões (contemplativa, cantando, sorriso), não para a
leitura estrutural neutra.

Nenhuma lacuna crítica foi identificada que exija solicitar nova foto: as
cinco imagens, combinadas, cobrem frontal neutro, 3/4, e três expressões
distintas (canto intenso, sorriso, contemplação). A ausência de uma foto de
perfil puro é uma limitação, não uma lacuna impeditiva para o sketch V04 (que
é apenas frontal).

## 2. Análise estrutural (Tarefa 2)

**Ferramentas usadas:** OpenCV (`opencv-python`, já presente no ambiente) com
os classificadores Haar já incluídos na própria instalação (`haarcascade_frontalface_alt2.xml`,
`haarcascade_eye_tree_eyeglasses.xml`) — nenhuma instalação ou download
adicional foi necessário. MediaPipe Face Mesh **não foi instalado**: dado
que as fotos têm resolução baixa a média e ângulos variados, uma malha de
468 pontos não agregaria precisão real sobre a leitura visual qualitativa, e
o objetivo aqui é uma leitura artística de proporções, não biométrica. Os
Haar cascades já disponíveis foram suficientes para localizar a face e os
olhos e gerar razões relativas simples.

**Natureza da medição:** essas são **estimativas algorítmicas auxiliares**,
não medidas antropométricas. Dependem de pose, expressão, compressão e
ângulo da câmera, e servem apenas para checar se a leitura visual está na
faixa plausível — nunca como prova de precisão.

| Foto | Face detectada | Olhos detectados | Distância interocular / largura da face (estimativa) |
|---|---|---|---|
| ref_01 | Não (ângulo extremo, oclusão pelas mãos) | — | — |
| ref_02 | Sim | 2 | ≈ 0,36 |
| ref_03 | Sim | 0 (olhos semicerrados pela expressão) | — |
| ref_04 | Não (ângulo 3/4 acentuado) | — | — |
| ref_05 | Sim | 1 (ângulo 3/4 oculta o outro) | — |

A única medição interocular confiável (ref_02, frontal) ficou em ≈0,36 em
relação à largura da face detectada — dentro da faixa comum para rostos
humanos, sem indício de afastamento ou proximidade atípica dos olhos.

**Observações visuais qualitativas (leitura humana sobre as 5 fotos, não
medição automática):**

- **Formato do rosto:** oval alongado, mandíbula não muito larga, queixo
  moderado e levemente arredondado.
- **Testa:** largura média; leve recuo temporal (entradas discretas) visível
  em ref_02 e ref_05.
- **Linha capilar:** cabelo escuro, denso, penteado para trás, com leve
  volume/onda; consistente nas 5 fotos apesar dos ângulos diferentes.
- **Olhos:** castanho-escuros, formato amendoado, abertura e distância
  dentro da faixa comum (ver estimativa acima).
- **Sobrancelhas:** espessas, retas a levemente arqueadas, escuras, bem
  definidas.
- **Nariz:** reto, comprimento médio; alargamento da base mais visível em
  ref_03, mas isso é consistente com o esforço vocal da expressão (cantando
  forte), não necessariamente um traço estrutural fixo.
- **Distância nariz–boca (filtro):** curta a média; parcialmente coberta
  pelo bigode em todas as fotos.
- **Lábios:** espessura média; lábio superior parcialmente coberto pelo
  bigode.
- **Bochechas:** volume moderado; mais evidente no sorriso de ref_04 (efeito
  esperado de expressão, não estrutura em repouso).
- **Mandíbula/queixo:** definida mas não angular; barba por fazer leve
  (stubble) visível no queixo em ref_02 e ref_05.
- **Orelhas:** parcialmente visíveis apenas em ref_02 (cabelo cobre parte);
  dado insuficiente para avaliação detalhada — não há base visual para
  afirmar formato ou tamanho com confiança.
- **Bigode:** traço marcante e consistente nas 5 fotos — cheio, escuro,
  estilo "ferradura"/clássico, descendo levemente nas laterais da boca.
  É provavelmente o elemento isolado mais distintivo para reconhecimento.
- **Assimetrias naturais:** leve assimetria no sorriso percebida em ref_04
  (um lado sobe mais que o outro) — observação visual pontual, não medida.

Overlays com caixa delimitadora da face, linha central e linha de terços
(guia clássica de proporção), além dos dados brutos em JSON, foram salvos
exclusivamente em `references/original/filipe/analysis/` (ignorado pelo
Git) e não são reproduzidos aqui.

## 3. Comparação com as versões reprovadas V01–V03 (Tarefa 3)

As três versões já reprovadas por Silas não são sketches em preto e branco:
são renderizações coloridas, com acabamento semi-fotorrealista (V01 é uma
folha de personagem completa com múltiplos ângulos/expressões; V02 e V03 são
retratos frontais únicos). Comparando-as visualmente com as 5 fotos de
referência, os desvios estruturais mais relevantes observados foram:

1. **Excesso de textura fotorrealista.** As três versões usam sombreamento e
   textura de pele muito próximos de um retrato fotográfico/editorial, em vez
   de um traço de anime 2D. Isso contraria diretamente REI-D-007 (anime 2D
   semirrealista) e o que a Tarefa 5 pede para o V04 (sem textura
   fotorrealista).
2. **Bigode mais fino e "arrumado" do que o real.** Nas 3 versões o bigode
   está visivelmente mais fino e estilizado (estilo "galã clássico") do que o
   bigode cheio e denso observado nas 5 fotos de referência. Como o bigode é
   um dos traços mais distintivos da pessoa real, esse é provavelmente o
   desvio que mais compromete o reconhecimento.
3. **Idealização do nariz e da mandíbula.** O nariz aparece mais fino/refinado
   e a mandíbula mais esculpida/definida do que as referências sugerem — um
   padrão de suavização estética que distancia o resultado da estrutura
   observada.
4. **Olhar mais "suave" que o observado.** Em V02 e V03 a expressão do olhar
   lembra um retrato editorial gentil, diferente do olhar mais direto e
   levemente mais sério visto em ref_02/ref_05.
5. **Cabelo com brilho de renderização 3D.** Nas 3 versões o cabelo tem
   reflexos de luz fortes e modelados, enquanto nas fotos reais o cabelo é
   mais opaco e denso.
6. **Escopo maior que o necessário agora.** V01 inclui múltiplos ângulos,
   expressões e figurino completo — fora do escopo do V04 atual (apenas
   cabeça/pescoço, frontal único, preto e branco).

Essas observações são leituras visuais comparativas, não há acesso aos
motivos exatos que Silas usou para reprovar cada versão — por isso são
registradas como desvios identificáveis, não como lista exaustiva de causas
de reprovação.

## 4. Limitações

- Nenhuma das 5 fotos é simultaneamente frontal, neutra e de alta resolução;
  ref_02 é a que mais se aproxima disso.
- As estimativas de OpenCV dependem de ângulo/expressão/compressão e não
  substituem leitura humana — usadas aqui só como checagem de plausibilidade.
- Não foi feita (nem solicitada) qualquer identificação biométrica ou
  reconhecimento facial automatizado.
- Avaliação de orelhas ficou sem base visual suficiente nas 5 fotos.
- A validação final de semelhança é de Silas, não deste documento.
