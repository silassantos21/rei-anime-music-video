# Guia Estrutural — Filipe Marques (REI-CH-001)

Guia objetivo derivado de `docs/AUDITORIA_FACIAL_FILIPE.md`, para orientar o
prompt de geração do sketch V04 e, depois, a estilização definitiva do
personagem. Não contém imagens nem coordenadas faciais.

## 1. Hierarquia das referências

1. **ref_02 — referência frontal principal.** Frontal genuína, olhar direto,
   iluminação uniforme, ambos os olhos visíveis e simétricos.
2. **ref_05 — referência complementar de ângulo e cabelo.** 3/4, útil para
   têmporas, volume de cabelo e leitura de mandíbula de outro ângulo; não
   usar isolada como base frontal (iluminação lateral, corte circular).
3. **ref_01, ref_03, ref_04 — apoio de expressão e ambientação.** Cabeça
   inclinada/contemplativa (ref_01), canto intenso de boca aberta (ref_03),
   sorriso aberto (ref_04). Não usar como base estrutural neutra isolada.
4. **sketch_v01 / v02 / v03 — referências negativas.** Usar apenas para
   identificar o que evitar (ver seção 4); nunca como base positiva de
   estilo, traço ou proporção.

## 2. Características prioritárias (fixas entre cenas)

- **Bigode cheio e escuro, estilo clássico/"ferradura".** É o traço isolado
  mais distintivo da pessoa real — não pode ser afinado, estreitado nem
  estilizado a ponto de mudar sua densidade ou formato.
- Sobrancelhas grossas, retas a levemente arqueadas, escuras.
- Cabelo escuro, denso, penteado para trás, com leve volume/onda e leve
  recuo temporal.
- Olhos castanho-escuros, formato amendoado.
- Tom de pele moreno médio.
- Mandíbula moderada, não excessivamente definida nem angular.

## 3. Proporções qualitativas/relativas

(Leituras relativas, não medidas absolutas — ver limitações na auditoria.)

- Formato do rosto: oval alongado.
- Testa: largura média.
- Distância interocular: moderada (nem larga nem estreita) — estimativa
  auxiliar ≈0,36 da largura do rosto na única foto frontal mensurável.
- Nariz: reto, comprimento médio.
- Filtro (nariz–boca): curto a médio.
- Queixo: moderado, levemente arredondado.

## 4. O que pode ser simplificado no anime

- Textura de pele: reduzir para sombreamento plano/cel-shading, sem poros,
  sem textura fotorrealista.
- Rugas finas de expressão: podem virar linhas de sombreamento estilizadas
  simples.
- Barba por fazer (stubble): pode virar uma sombra leve e uniforme no
  queixo/mandíbula, sem textura individual de pelos.
- Reflexos de cabelo: simplificar para blocos de luz/sombra típicos de
  anime, não brilho de render 3D.

## 5. Erros a evitar (com base na comparação com V01–V03)

1. Não afinar nem estilizar o bigode — manter cheio e denso.
2. Não idealizar o nariz nem esculpir a mandíbula além do observado.
3. Não aplicar sombreamento ou textura fotorrealista/editorial.
4. Não suavizar o olhar a ponto de perder a seriedade observada em
   ref_02/ref_05.
5. Não usar reflexos de cabelo com aspecto de renderização 3D.
6. Não incluir múltiplos ângulos, expressões ou figurino completo nesta
   etapa — o V04 é um único sketch frontal, cabeça e pescoço, preto e
   branco.

## 6. Nota final

A validação final de semelhança e aprovação de qualquer traço é de Silas.
Este guia organiza observações já feitas na auditoria; não introduz
critérios novos de aprovação.


## 7. Atualização da direção artística — 31/12/2026

A V04 em grafite foi aprovada como referência facial oficial (REI-D-011) e prevalece sobre descrições genéricas anteriores. A interpretação de bigode estilo ferradura e a recomendação de aumentar densidade não devem orientar a geração; preservar o contorno da V04 e das fotos. ANIME-V02, com marcas de expressão suavizadas, foi aprovada como base para cor (REI-D-012). COR-V01 foi gerada a partir dela e das referências fotográficas ref_02/ref_05, aprovada por Silas (REI-D-014), sem validar ainda mobilidade ou proporções em outros ângulos. Consulte CHATGPT_CONTEXT.md e PROJECT_STATE.yaml para o estado vigente.

O estudo de corpo inteiro BODY-V01 utiliza COR-V01 diretamente como base facial e quadros do clipe apenas para figurino e proporção corporal. Não acrescentar adornos nem redefinir o rosto. BODY-V01 foi aprovada por Silas (REI-D-015).

MODEL-V01 é a primeira prancha de quatro vistas, com COR-V01 como referência facial direta e BODY-V01 como referência de corpo e vestuário. Quadros do clipe apoiam a leitura dos ângulos. A traseira do figurino é uma interpretação conservadora. A prancha foi aprovada por Silas (REI-D-016); nenhuma das imagens deve ser publicada no repositório público.

FACE-V01: prancha dedicada de cabeça e pescoço (frontal, três-quartos e perfil dos dois lados), baseada diretamente em COR-V01 e SK-V04. A geometria do queixo deve permanecer moderada e arredondada, sem prolongamento ou angulação excessiva; preservar nariz, bigode, olhos, cabelos e idade. Os quadros do clipe (~61,5s e ~148,5s) orientam os perfis. FACE-V01 foi aprovada por Silas (REI-D-017). Para closes, o retrato COR-V01 continua sendo referência principal.

Prancha de expressões: retomada autorizada em REI-D-018. EXPR-V01 gerada; revisão pontual autorizada em REI-D-019. Mudanças expressivas devem preservar geometria facial e idade aparente. Traço, sombreamento e iluminação podem ser ajustados em futura validação de estilo sem redefinir a identidade.

Sorriso: característica prioritária reforçada por Silas. Usar foto real sorrindo e quadro ~22,5s do clipe como referência para o levantar das bochechas, estreitamento natural dos olhos, cantos da boca, dentes e movimento do bigode. Evitar sorriso genérico, exagero de dentes ou alterações do maxilar e idade. COR-V01 prevalece na geometria facial.

EXPR-V02: rever apenas os dentes do sorriso aberto (manter boca, bigode e contorno facial) e suavizar as sobrancelhas no canto intenso sem perder expressividade. As quatro outras expressões devem permanecer como em EXPR-V01. EXPR-V02 aprovada por Silas (REI-D-020).

A edição generativa não manteve igualdade pixel a pixel nos painéis não solicitados; manter os quatro painéis correspondentes da EXPR-V01 como fonte original no caso de uso técnico que exija preservação literal, até validação de Silas.

VIS-V01: preservar nariz, contorno de lábios, bigode, dentes, mandíbula e queixo da identidade aprovada. As formas de boca são referências técnicas e devem ser combinadas com as expressões sem deformar o rosto. Ver `docs/GUIA_VISEMAS_FILIPE.md`.

VIS-V02 (REI-D-021): revisar apenas o contato dos lábios em M/B/P e a elevação da ponta da língua para L no grupo L/T/D/N, sem alterar identidade ou os dez outros visemas. A prancha revisada foi aprovada por Silas (REI-D-022).
