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
**Status:** aprovada. **Execução:** não iniciada (aguardando etapa de design
de personagens).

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

---

## Pendências de decisão (não são decisões — aguardam avaliação)

- Traço final do estilo anime 2D semirrealista (depende de testes de
  mobilidade/consistência — REI-D-007).
- Mapeamento preciso da letra aos timecodes da gravação (ver
  `docs/MAPA_MUSICAL_PRELIMINAR.md` — depende de validação auditiva humana ou
  transcrição assistida).
- Confirmação das variações de letra ("Do"/"No sepulcro",
  "nosso Deus"/"o nosso Deus") contra a gravação real.
- Uso ou não do filtro `whisper` do FFmpeg (requer download de modelo
  ggml) para apoiar a verificação da letra — ferramenta gratuita recomendada,
  ainda não baixada nem executada.
- Necessidade ou não de instalar o Blender, dado que a GPU local (MX550,
  2 GB VRAM) tem capacidade limitada para pipelines de IA generativa mais
  pesados.
