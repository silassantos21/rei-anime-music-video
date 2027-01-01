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

**Etapa 03 — transição para prova de conceito cinematográfica híbrida (REI-D-028).** As referências estáticas de Filipe, incluindo EYE-V01, continuam aprovadas. Testes A V01 e V02 concluídos e tecnicamente viáveis, mas não aprovados artisticamente; V03/B/C suspensos. KF01-V03 e P03-A no Flow aprovados (REI-D-029), nota artística preliminar 8,2/10. Próxima etapa: planejar e aprovar P03-B (mobilidade corporal expressiva), quadro-chave e envio específico antes de gerar. Claude auxilia na montagem/correções locais; nenhum custo financeiro autorizado. Ver [relatório P03-A e plano P03-B](docs/RELATORIO_P03A_PLANO_P03B_FLOW.md). Ver [plano Flow](docs/PLANO_PROVA_CONCEITO_FLOW.md), [PROJECT_STATE.yaml](PROJECT_STATE.yaml), [DECISIONS.md](DECISIONS.md) e [relatório V02](docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md). Mapa emocional permanece como método aprovado, ainda não preenchido.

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
- Prova híbrida limitada autorizada (REI-D-028); produção integral, novos rigs e serviços pagos sem autorização. Referências privadas não devem ser enviadas a serviços externos sem consentimento específico de Silas.
- Nenhuma modificação destrutiva nos materiais originais.
- Nenhuma distribuição pública de material protegido por direitos autorais
  sem autorização.

## Materiais originais

Os arquivos de referência (vídeo e letra) usados como fonte primária estão em
`references/original/` e **não são versionados** (ver `.gitignore`). Qualquer
colaborador que clone este repositório precisa obter esses arquivos
separadamente, por canal autorizado por Silas.
