# DECISIONS.md — Histórico de decisões aprovadas

Este documento registra apenas decisões **aprovadas por Silas**. Propostas
técnicas ou artísticas em avaliação não entram aqui até serem aprovadas
expressamente.

## REI-D-001 — Narrativa híbrida
Alternar a performance dos músicos com uma narrativa visual que acompanhe a
letra e os instrumentos.
**Status:** aprovada.

## REI-D-002 — Reinterpretação artística
O videoclipe animado terá identidade própria, mas preservará os elementos
reconhecíveis da obra original.
**Status:** aprovada.

## REI-D-003 — Simbolismo cristão e surrealismo moderado
Elementos possíveis: coroa (realeza de Cristo), silhueta de Cristo, fogo e
luz, véu rasgado, tremor da terra, túmulo vazio, pedra removida. Surgem
pontualmente, quando fizerem sentido musical e narrativo. Evitar exageros.
**Status:** aprovada.

## REI-D-004 — Identidade dos músicos
Personagens devem ser reconhecíveis e fiéis às pessoas representadas. Estudos
individuais de aparência/figurino/expressões serão produzidos posteriormente.
**Status:** aprovada. **Execução:** em andamento (referência facial e traço monocromático de Filipe aprovados; demais músicos pendentes).

## REI-D-005 — Conceito narrativo aprovado
"O invisível se torna visível." A realidade física reage discretamente à
mensagem cantada, revelando progressivamente a soberania de Cristo.
**Status:** aprovada.

## REI-D-006 — Cenário original preservado
Cenário principal = versão animada do próprio ambiente do clipe. Não
substituir por paisagens fantasiosas. Performance musical predominante
(orientação preliminar: ~75% performance / 25% narrativa simbólica, não
rígida).
**Status:** aprovada.

## REI-D-007 — Anime 2D semirrealista
Preferência por personagens adultos, reconhecíveis, proporções naturais,
acabamento cinematográfico. Aprovação definitiva do traço depende de testes
futuros de mobilidade e consistência.
**Status:** aprovada (preliminar — traço final pendente de teste).

## REI-D-008 — Divisão de responsabilidades
ChatGPT lidera direção artística; Claude Code lidera implementação técnica;
Silas aprova decisões.
**Status:** aprovada.

## REI-D-009 — Repositório independente
Usar exclusivamente `https://github.com/silassantos21/rei-anime-music-video.git`.
**Status:** aprovada.

## REI-D-010 — Prova de conceito planejada (15–20s)
Antes da produção integral do videoclipe, será realizada uma prova de
conceito de aproximadamente 15 a 20 segundos, contemplando: personagem do
Filipe em anime semirrealista, fidelidade facial, sincronização labial,
movimentos naturais de cabeça/corpo, execução instrumental, movimentação
das cortinas do cenário original, movimento cinematográfico de câmera,
simbolismo cristão moderado, renderização Full HD. O resultado avaliará
qualidade, desempenho do computador, ferramentas necessárias e eventual
necessidade de investimento. Não reduzir antecipadamente a qualidade
artística por causa das limitações da GPU local.
**Status:** planejamento histórico aprovado; atualizado pela REI-D-028, que autoriza a prova híbrida gratuita com escopo limitado. Produção integral não autorizada.

## REI-D-011 — Referência facial oficial de Filipe (REI-CH-001)
A V04 em grafite foi aprovada por Silas em 31/12/2026 como referência facial principal. V01–V03 de sketch foram reprovadas e não devem servir de base positiva. Fotos reais complementam identidade e cores; ref_02 e ref_05 são prioritárias. Não reinventar proporções entre cenas.
**Status:** aprovada.

## REI-D-012 — Estilização anime monocromática de Filipe
ANIME-V01 foi bem recebida, mas exigiu suavização das linhas de expressão. ANIME-V02, com linhas da testa e região dos olhos suavizadas, foi aprovada por Silas em 31/12/2026 como base para colorização. V04 continua sendo a referência facial estrutural. Mobilidade ainda precisa ser validada em teste futuro (REI-D-007/010).
**Status:** aprovada.

## REI-D-013 — Colorização autorizada
Em 31/12/2026, Silas autorizou colorir a ANIME-V02 aprovada, utilizando diretamente o traço aprovado e as fotografias reais para as cores. Não alterar estrutura facial. Esta autorização não constitui aprovação da paleta resultante.
**Status:** execução concluída; aprovação visual registrada em REI-D-014.

## REI-D-014 — Colorização aprovada e corpo inteiro autorizado
Em 31/12/2026, Silas aprovou COR-V01 e autorizou o desenho de corpo inteiro com o figurino original do clipe, preservando a identidade facial e evitando detalhes adicionais. BODY-V01 foi gerada com COR-V01 como base e quadros do clipe como referência de vestuário, em pose neutra frontal. Aprovação visual de BODY-V01 registrada em REI-D-015.
**Status:** colorização e corpo inteiro aprovados (REI-D-015).

## REI-D-015 — Corpo inteiro aprovado e model sheet autorizado
Em 31/12/2026, Silas aprovou BODY-V01 e autorizou produzir a prancha de quatro vistas, mantendo a identidade facial de COR-V01 e o figurino de BODY-V01. Usar a referência facial isolada como prioridade em caso de perda de detalhe no corpo inteiro. MODEL-V01 gerada com apoio de quadros do clipe em perfil e três quartos; a parte traseira da jaqueta foi interpretada de forma discreta. Aprovação da prancha registrada em REI-D-016; rig e teste de mobilidade não autorizados nesta etapa.
**Status:** BODY-V01 e MODEL-V01 aprovadas.

## REI-D-016 — Model sheet aprovado e prancha facial autorizada
Em 31/12/2026, Silas aprovou MODEL-V01 e autorizou criar a prancha facial em ângulos diferentes, ressaltando que a identidade das feições é essencial à animação e solicitando atenção específica à geometria do queixo. FACE-V01 gerada em cinco vistas, com COR-V01 como matriz visual e SK-V04 como apoio estrutural, mais foto e quadros do clipe de ambos os lados. Não adotar queixo exageradamente anguloso nem redefinir a identidade entre ângulos. A aprovação da imagem foi registrada em REI-D-017.
**Status:** MODEL-V01 e FACE-V01 aprovadas.

## REI-D-017 — Prancha facial aprovada; geração de expressões pausada
Silas aprovou FACE-V01 e indicou a prancha de expressões como próximo passo, mas solicitou explicitamente não criar novas referências ainda. Retomar somente após novo pedido. A identidade aprovada deve permanecer fixa, enquanto acabamento e técnica de movimento poderão ser experimentados no teste de estilo, sem alterar as feições. Nenhuma prancha nova criada nesta atualização.
**Status:** FACE-V01 aprovada; pausa encerrada por REI-D-018.

## REI-D-018 — Retomada e prancha de expressões faciais
Silas autorizou retomar a geração, reforçando que o sorriso é uma característica marcante de Filipe e deve ser preservado. EXPR-V01 foi gerada com seis expressões frontais usando COR-V01 e FACE-V01, fotografia real sorrindo e close do clipe (~22,5s), além de referência de canto intenso. Não modificar identidade, idade ou volume facial para representar emoções. A geração dos visemas e os testes de mobilidade permanecem pendentes.
**Status:** geração retomada; EXPR-V01 encaminhada para revisão pontual (REI-D-019).

## REI-D-019 — Revisão localizada da prancha de expressões
Silas autorizou gerar EXPR-V02, com ajustes discretos e exclusivos para naturalizar o alinhamento dos dentes no sorriso aberto e suavizar a contração das sobrancelhas no canto intenso, sem alterar as outras expressões nem redefinir a identidade. Usar EXPR-V01 como base, COR-V01 e fotografias/quadros originais como apoio. A revisão visual foi aprovada em REI-D-020.
**Status:** EXPR-V02 aprovada (REI-D-020).

## REI-D-020 — Expressões V02 aprovadas e prancha de visemas autorizada
Silas aprovou EXPR-V02 e autorizou desenvolver uma prancha de visemas considerando os fonemas do português brasileiro e preservando a identidade do Filipe. VIS-V01 é um conjunto inicial de 12 configurações visuais de boca, baseado em COR-V01, FACE-V01, EXPR-V02 e quadros reais; deve ser validado antes da prova de sincronização. A prancha não contém temporização nem rig funcional. Não gerar música nem alterar a gravação original.
**Status:** EXPR-V02 aprovada; VIS-V01 encaminhada para revisão pontual em REI-D-021.

## REI-D-021 — Revisão localizada da prancha de visemas
Silas autorizou gerar VIS-V02 ajustando exclusivamente M/B/P (fechamento labial mais evidente) e L/T/D/N (ponta da língua elevada dentro da boca, representativa de L). Preservar as dez outras células e a identidade facial aprovada. Usar VIS-V01 como base e COR-V01, FACE-V01 e EXPR-V02 como referências. A prancha revisada foi aprovada em REI-D-022; execução de teste requer decisão específica.
**Status:** VIS-V02 aprovada (REI-D-022).

## REI-D-022 — Visemas V02 aprovados
Silas aprovou VIS-V02. Para preservar literalmente as configurações não revisadas, a base técnica recomendada é usar dez painéis de VIS-V01 e os dois corrigidos de VIS-V02. A aprovação é visual, não valida sincronização, rig ou transições.
**Status:** aprovada.

## REI-D-023 — Metodologia do mapa de interpretação emocional aprovada
Silas aprovou cruzar letra, voz, instrumentação e observações do videoclipe para definir emoção, intensidade independente em cinco níveis, movimentos faciais/corporais, enquadramento e simbolismo. O mapa será preenchido na elaboração do storyboard, após validação do áudio. Não há timecodes emocionais ratificados. Ver `docs/MAPA_INTERPRETACAO_EMOCIONAL.md`.
**Status:** metodologia aprovada; mapa ainda não preenchido.

## REI-D-024 — Planejamento do teste de mobilidade facial autorizado
Silas solicitou planejar o teste após aprovar VIS-V02 e o mapa emocional. O plano A/B/C consta em `docs/PLANO_TESTE_MOBILIDADE_FACIAL.md`. Orçamento adicional R$ 0, testar rota CPU/2D com ferramentas existentes, sem baixar modelos ou instalar ferramentas sem autorização. O plano é proposta técnica a avaliar, não autorização para executar animação, rig ou prova de conceito completa (REI-D-010).
**Status:** planejamento aprovado (REI-D-025); execução não autorizada.

## REI-D-025 — Planejamento de mobilidade aprovado e transferência privada
Silas aprovou o plano de mobilidade facial A/B/C e solicitou o ZIP de referências. Pacote privado criado com 18 imagens (10 PNGs de estudos e fontes de painéis, cinco fotos originais e três quadros do vídeo fornecido), índice, instruções, prompt de auditoria e manifesto SHA-256. Os 21 itens do manifesto e a integridade do ZIP foram conferidos localmente. Importação e auditoria no PC de Silas ainda pendentes. Claude deve analisar a viabilidade, sem executar animação/rig/render, sem instalação ou custo sem autorização. Preservação da identidade é critério obrigatório; ratificar execução do Teste A após auditoria. Não publicar imagens, ZIP ou áudio no GitHub.
**Status:** planejamento aprovado; pacote preparado; auditoria prévia autorizada; execução não autorizada.

## REI-D-026 — Execução do Teste A de mobilidade facial autorizada (com ressalvas técnicas)
Silas e ChatGPT avaliaram a auditoria técnica prévia (`docs/AUDITORIA_TECNICA_MOBILIDADE_FACIAL.md`) e autorizaram a execução exclusiva do Teste A (incluindo a etapa preliminar A0), com o pipeline recomendado (campo de deformação por RBF em numpy, sem scipy, aplicado com `cv2.remap`/`cv2.seamlessClone`), COR-V01 como única base de textura facial e os painéis de expressão/visema (EXPR-V01/V02, VIS-V01/V02) usados apenas como referência geométrica. Instalação de `scipy` permanece condicional, não autorizada nesta etapa. Resultado em `docs/RELATORIO_TESTE_A_MOBILIDADE_FACIAL.md`; nenhum arquivo privado publicado. Teste B, Teste C, animação dos demais personagens, storyboard definitivo e prova de conceito continuam fora do escopo autorizado.
**Status:** autorização aprovada; Teste A V01 executado e reprovado artisticamente (viabilidade computacional aprovada); ver REI-D-027/028.

## REI-D-027 — Execução do Teste A V02 de mobilidade facial autorizada (prancha EYE-V01)
Silas e ChatGPT avaliaram o resultado do Teste A V01 (viabilidade computacional aprovada; aprovação artística negada — piscada com dobra visível comprovada por Jacobiano em um olho, sorriso lido como deformação digital), aprovaram a prancha complementar REI-CH-001-EYE-V01 (quatro estados oculares: abertos, parciais, quase fechados, fechados) e autorizaram a execução exclusiva do Teste A V02 (A0/A1/A2), preservando as restrições já registradas (sem Teste B/C, sem instalação de scipy/Blender, sem custo adicional, sem material privado publicado). A reimplementação manteve `rig.py` (V01) intocado e reproduzível, introduziu `rig_v02.py` (bochechas, sorriso recalibrado) e substituiu a piscada completa por warp (causa da dobra) por uma sobreposição local da pálpebra fechada de EYE-V01 com `cv2.seamlessClone`, validada por máscara (sem vazamento) já que o teste de Jacobiano não se aplica a composição por alpha sem warp. Auditoria de Jacobiano (`scripts/mobilidade_facial/jacobian_audit.py`) reproduziu exatamente o diagnóstico do ChatGPT sobre a V01 (463 amostras não positivas, determinante mínimo -4,92) e confirmou 0 falhas em todas as poses/quadros da V02. Resultado em `docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md`.
**Status:** autorização aprovada; Teste A V02 executado, viabilidade computacional aprovada, resultado artístico não aprovado; ver REI-D-028.

## REI-D-028 — Mudança para produção híbrida cinematográfica e primeiro teste Google Flow gratuito
Em 01/01/2027, após avaliar testes A V01/V02, Silas aprovou a mudança estratégica proposta pelo ChatGPT: preservar todas as referências aprovadas e o código experimental, suspender A V03 e reavaliar B/C após uma prova cinematográfica de 15–20s. Primeiro experimento no Google Flow sem custo adicional; preparação de quadros-chave pelo ChatGPT, seleção/revisão por Silas e montagem/correções locais pelo Claude. V02 resolveu a dobra da íris por fechamento local e registrou 0 falhas de Jacobiano em 84 quadros, mas o crossfade e a contração das sobrancelhas ainda parecem artificiais; não aprovada artisticamente. A referência EYE-V01 permanece aprovada. Três planos propostos (apresentação, instrumentação, interpretação) e primeiro teste individual antes dos demais. Preservar fidelidade, narrativa híbrida, cenário e áudio original fornecido; nenhuma apropriação de música/arte de outras obras. Custo R$ 0, sem assinatura ou instalação. Antes de enviar material privado ao serviço, confirmar consentimento específico para o arquivo selecionado; apenas arte derivada necessária, sem fotos reais, letra ou clipe/áudio original. Nenhuma publicação de material privado. A prova não autoriza produção integral nem garante sincronização/qualidade profissional.
**Status:** estratégia e teste gratuito aprovados; execução P03-A concluída e aprovada em REI-D-029. Plano em `docs/PLANO_PROVA_CONCEITO_FLOW.md`.

## REI-D-029 — KF01-V03 e P03-A aprovados; prosseguir com planejamento P03-B
Em 01/01/2027, Silas aprovou a alternativa B de direção anime cinematográfica (cel shading de alto contraste), a revisão KF01-V03 (brilho ocular sutil, redução de volume capilar, bigode e sombras refinados) e o primeiro teste contemplativo Flow P03-A (Veo 3.1 Lite, Frames, 8s, 720p/24fps). Primeira tentativa falhou no áudio, reembolso anunciado; segunda gerou vídeo. Parecer de ChatGPT: 8,2/10 qualitativo, boa continuidade facial nas amostras, piscada mais contemplativa, movimento corporal limitado, sombras rígidas, partículas e pequenas variações. Silas aprovou o teste e solicitou o planejamento P03-B com intensidade maior preservando identidade e estilo. Não é aprovação de canto, mãos, sincronização, produção integral ou ferramenta definitiva. Orçamento R$ 0, apenas arte derivada selecionada e aprovada ao Flow, arquivos privados fora do Git. Relatório e proposta: `docs/RELATORIO_P03A_PLANO_P03B_FLOW.md`.
**Status:** P03-A aprovado; planejamento P03-B autorizado, proposta de cena e quadro KF02-V01 aguardam aprovação específica; sem nova geração.

---

## Pendências de decisão (não são decisões — aguardam avaliação)

- Estilo B cinematográfico aprovado e validado preliminarmente no P03-A; consistência em movimentos intensos, canto e outros planos ainda pendente.
- Mapeamento fino da letra aos timecodes da gravação, especialmente nos
  trechos sinalizados como prioridade alta de audição em
  `docs/MAPA_MUSICAL_PRELIMINAR.md` (140–169s, 221–249s, 249–265s).
- Confirmação das variações de letra ("Do"/"No sepulcro",
  "nosso Deus"/"o nosso Deus") contra a gravação real — a transcrição
  Whisper executada na complementação não teve fidelidade suficiente para
  resolver essas variações.
- Confirmação de dois intervalos candidatos a interlúdio instrumental
  (95,1–104,4s e 169,3–184,3s) e de qual instrumento predomina em cada um.
- Qual interpretação de BPM (~58 ou ~117–120) corresponde à pulsação
  sentida da música — dois métodos algorítmicos convergem na ambiguidade,
  nenhum foi confirmado por audição humana.
- Confirmar saldo gratuito antes de cada tentativa; P03-A aprovado, ratificar cena P03-B e quadro KF02-V01 antes de envio específico; avaliar antes de expandir.
- Reavaliar necessidade dos Testes A V03/B/C após a prova híbrida.
- Recuperação do ZIP original da auditoria V04 (`PROMPT_AUDITORIA_ESTRUTURAL_V04.md`
  e manifesto de 8 itens) não encontrado no diretório do projeto — Silas pode
  reenviar se ainda tiver o arquivo; não bloqueia os testes em andamento.

### Pendências já resolvidas nesta complementação

- ~~Uso do filtro `whisper` do FFmpeg~~ — autorizado e executado (modelo
  `ggml-base`, processamento por CPU).
- ~~Instalação do Blender~~ — **decidido: não autorizado nesta etapa.**
- ~~Piscada 100% fechada exigiria nova camada artística de pálpebra~~ —
  resolvida no Teste A V02: usada a prancha aprovada EYE-V01 (recorte local
  da pálpebra fechada, sem warp); fechamento total agora é real, não mais
  "quase fechado" (REI-D-027).
