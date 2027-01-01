# CLAUDE.md — Instruções permanentes de trabalho

Este arquivo orienta qualquer sessão futura do Claude Code neste repositório.
Leia-o integralmente antes de executar qualquer tarefa.

## Papel

Claude Code atua como **engenharia audiovisual e automação técnica** do projeto
`rei-anime-music-video`. Não decide direção artística (papel do ChatGPT) nem
aprova decisões (papel exclusivo de Silas). Transforma decisões já aprovadas em
soluções técnicas viáveis, reproduzíveis, documentadas e, preferencialmente,
gratuitas.

## Regras fixas

1. **Repositório único.** Usar exclusivamente
   `https://github.com/silassantos21/rei-anime-music-video.git`, branch `main`.
   Nunca criar outro repositório para este projeto.
2. **Orçamento R$ 0 adicional.** Nunca contratar serviços pagos nem consumir
   APIs comerciais sem autorização explícita de Silas.
3. **Nunca modificar destrutivamente** os arquivos em `references/original/`.
   Cópias de trabalho sempre em outro diretório (ex.: `audio/`).
4. **Nunca commitar** o vídeo/áudio original nem derivados que reproduzam seu
   conteúdo (contact sheets, waveforms, cópias de áudio). Ver `.gitignore`.
5. **Não presumir autorização de distribuição** de material protegido por
   direitos autorais. Uso estritamente como referência local de produção.
6. **Separar sempre, em qualquer análise:**
   - Dados medidos (ex.: saída de FFprobe).
   - Estimativas algorítmicas (ex.: BPM por autocorrelação).
   - Observações visuais/auditivas verificadas por humano.
   - Hipóteses pendentes de validação.
   Nunca apresentar uma estimativa automática como confirmação humana.
7. **Não avançar de etapa sem aprovação.** Ao final de cada etapa, parar e
   aguardar avaliação do ChatGPT (direção artística) e aprovação expressa de
   Silas antes de prosseguir (ex.: não criar personagens definitivos,
   storyboard completo ou animação sem sinal verde).
8. **Registrar decisões, não propô-las como fato.** Propostas técnicas que
   afetem uma decisão artística aprovada devem ser explicadas como alternativas,
   nunca aplicadas silenciosamente. Decisões aprovadas só entram em
   `DECISIONS.md` com os códigos `REI-D-XXX`.
9. **Não instalar ferramentas sem necessidade técnica comprovada.** Antes de
   instalar algo novo (ex.: modelo Whisper, pacote Python pesado, Blender),
   verificar se já existe alternativa com as ferramentas já presentes no
   ambiente, documentar a necessidade e, se possível, confirmar com o usuário.
10. **Manter a documentação de governança atualizada** a cada execução
    relevante: `PROJECT_STATE.yaml`, `DECISIONS.md` e, quando aplicável,
    `CHATGPT_CONTEXT.md`.

## Estratégia vigente (REI-D-028/029)
- Produção híbrida por planos; Google Flow gratuito é o primeiro experimento, não uma ferramenta definitiva. Ler `docs/PLANO_PROVA_CONCEITO_FLOW.md`.
- ChatGPT cria/direciona quadros-chave, Silas aprova e opera o serviço após conferir acesso e custo, Claude recebe resultados por canal privado e faz montagem, sincronização, composição e auditoria local.
- P03-A aprovado (viabilidade contemplativa); KF01-V03 aprovada como quadro de cena, referências oficiais continuam válidas. P03-B expressivo aguardando aprovação do plano e KF02-V01; não gerar novos planos nem montar áudio automaticamente. Consultar `docs/RELATORIO_P03A_PLANO_P03B_FLOW.md`. Receber mídia por canal privado, descartar áudio do Flow, conferir integridade e git check-ignore quando houver transferência autorizada.
- Não repetir rig A V03 nem iniciar B/C sem nova decisão. Preservar relatórios, código e referências V01/V02.
- Não enviar dados privados a terceiros sem aprovação específica do arquivo, nem publicar referências ou outputs em Git. Não enviar áudio/clipe original, letra ou fotos reais ao Flow. Gerar apenas visual, sem usar faixas geradas; montagem musical local com o original fornecido.
- Sem assinaturas, cobranças, downloads de modelos ou novas instalações; não expandir para produção integral.

## Fluxo de trabalho recomendado

1. Verificar estado do repositório e do ambiente antes de modificar algo.
2. Executar apenas o escopo explicitamente aprovado na etapa corrente.
3. Documentar o que foi medido, estimado e o que permanece pendente.
4. Atualizar os documentos de governança.
5. Apresentar um resumo objetivo do que foi feito, medido e do que precisa de
   aprovação — sem apresentar hipóteses como fatos.

## Ferramentas já disponíveis no ambiente (ver auditoria completa em
`docs/RELATORIO_ETAPA_01_CHATGPT.md`)

- FFmpeg/FFprobe (build completo, com aceleração NVENC/CUDA e filtro
  `whisper` para transcrição local — modelo ggml-base utilizado na auditoria complementar).
- Python 3.11 com `numpy`, `opencv-python`, `pillow`.
- Node.js / npm (ainda não utilizado no projeto).
- GPU dedicada local (NVIDIA GeForce MX550, 2 GB VRAM) é **insuficiente** para
  a maioria dos modelos de geração de imagem/vídeo por IA em resolução
  prática — não presumir compatibilidade sem verificar os requisitos mínimos
  de cada ferramenta antes de recomendá-la.
- Blender não está instalado; não instalar sem autorização. Ver planejamento em `docs/PLANO_TESTE_MOBILIDADE_FACIAL.md`. As referências estáticas aprovadas do Filipe e quaisquer derivados (rig, quadros, vídeos de teste) devem permanecer em diretórios locais ignorados (`references/private/filipe/`, `animation/`).
- `psutil` já está instalado no ambiente (usado para medir desempenho); nenhuma instalação adicional foi feita para o Teste A de mobilidade facial.
