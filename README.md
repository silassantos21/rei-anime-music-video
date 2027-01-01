# REI (Ele é Rei) — Videoclipe em Animação Anime

Projeto independente para produção de uma versão animada, em estilo **anime 2D
semirrealista**, do videoclipe cristão *"Ele é Rei"*, de **Filipe Marques**,
reaproveitando o áudio original (música, voz e instrumentação preservados).

Este NÃO é um filtro de anime aplicado ao vídeo original, nem um universo
totalmente novo: é uma reinterpretação artística que preserva a identidade dos
músicos, o cenário, os figurinos, os instrumentos e a mensagem cristã da obra
original, com liberdade de enquadramento, câmera e simbolismo visual.

## Equipe e papéis

| Papel | Responsável |
|---|---|
| Direção e aprovações | Silas |
| Direção artística, narrativa, personagens, storyboard | ChatGPT |
| Engenharia audiovisual, análise técnica, scripts, automação | Claude Code |

Ver [CLAUDE.md](CLAUDE.md) para instruções permanentes de trabalho e
[DECISIONS.md](DECISIONS.md) para o histórico de decisões aprovadas.

## Estado do projeto

Projeto em **Etapa 03 — Design de personagens e planejamento de mobilidade facial**. As referências estáticas de Filipe foram aprovadas até VIS-V02 e o plano de mobilidade foi aprovado; auditoria técnica prévia **concluída** (ver `docs/AUDITORIA_TECNICA_MOBILIDADE_FACIAL.md`). Teste A V01 **executado** (`docs/RELATORIO_TESTE_A_MOBILIDADE_FACIAL.md`) teve viabilidade computacional aprovada mas aprovação artística negada; Teste A V02, com a prancha complementar EYE-V01 e fechamento ocular total corrigido, **executado** (ver `docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md`), aprovação artística pendente; Teste B, demais personagens, storyboard e animação definitiva ainda não produzidos. Mapa de interpretação emocional aprovado como método, ainda não preenchido. Ver [PROJECT_STATE.yaml](PROJECT_STATE.yaml)
para o estado detalhado e [docs/RELATORIO_ETAPA_01_CHATGPT.md](docs/RELATORIO_ETAPA_01_CHATGPT.md)
para o relatório histórico da auditoria. Ver [plano de mobilidade facial](docs/PLANO_TESTE_MOBILIDADE_FACIAL.md) e [mapa de interpretação emocional](docs/MAPA_INTERPRETACAO_EMOCIONAL.md).

## Estrutura de diretórios

```
references/     Materiais de referência. references/original/ contém o vídeo e a
                 letra originais fornecidos pelo usuário — protegidos por direitos
                 autorais, NUNCA commitados (ver .gitignore).
audio/           Cópias de trabalho e extrações de áudio derivadas do original
                 (ex.: WAV sem perdas para análise). Ignorado pelo Git: reproduz
                 conteúdo protegido.
characters/      Estudos de personagem (aparência, figurino, expressões,
                 proporções) dos músicos reais, a produzir em etapa futura.
environments/    Estudos do cenário animado (versão anime do ambiente do clipe
                 original), a produzir em etapa futura.
storyboard/      Storyboard da narrativa híbrida (performance + simbolismo),
                 a produzir em etapa futura.
animatic/        Animatic (storyboard com tempo/áudio), a produzir em etapa
                 futura.
animation/       Arquivos de animação em produção, a produzir em etapa futura.
scripts/         Scripts de automação, análise técnica e apoio à produção
                 (ex.: scripts/analise_audio.py).
renders/         Saídas renderizadas (intermediárias e finais). Ignorado pelo
                 Git por conter arquivos pesados.
docs/            Documentação de análise, auditoria e governança do projeto.
                 docs/analysis/ contém artefatos derivados do material original
                 (contact sheets, waveforms) e é ignorado pelo Git por reproduzir
                 conteúdo protegido.
```

## Documentos de governança

- [CLAUDE.md](CLAUDE.md) — instruções permanentes de trabalho do Claude Code.
- [CHATGPT_CONTEXT.md](CHATGPT_CONTEXT.md) — resumo consolidado para a direção artística (ChatGPT).
- [PROJECT_STATE.yaml](PROJECT_STATE.yaml) — estado de etapas, tarefas, arquivos e pendências.
- [DECISIONS.md](DECISIONS.md) — histórico de decisões aprovadas (códigos REI-D-XXX).

## Restrições vigentes

- Orçamento adicional: **R$ 0**. Sem serviços pagos, sem APIs comerciais.
- Nenhuma execução de animação, rig ou prova de conceito integral sem autorização expressa. Referências estáticas de Filipe aprovadas.
- Nenhuma modificação destrutiva nos materiais originais.
- Nenhuma distribuição pública de material protegido por direitos autorais
  sem autorização.

## Materiais originais

Os arquivos de referência (vídeo e letra) usados como fonte primária estão em
`references/original/` e **não são versionados** (ver `.gitignore`). Qualquer
colaborador que clone este repositório precisa obter esses arquivos
separadamente, por canal autorizado por Silas.
