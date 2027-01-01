# Plano de teste de mobilidade facial — REI-CH-001 (Filipe Marques)
Data: 31/12/2026 (planejamento); atualizado 01/01/2027. Estado: planejamento aprovado (REI-D-025); auditoria técnica prévia concluída (`docs/AUDITORIA_TECNICA_MOBILIDADE_FACIAL.md`); Teste A V01 executado e documentado em `docs/RELATORIO_TESTE_A_MOBILIDADE_FACIAL.md` (REI-D-026) — viabilidade computacional aprovada, aprovação artística negada (piscada com dobra comprovada por Jacobiano; sorriso lido como deformação digital); Teste A V02 (prancha complementar EYE-V01, fechamento ocular total corrigido) executado e documentado em `docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md` (REI-D-027), aprovação artística pendente; Teste B e C ainda não autorizados. Não é a prova de conceito cinematográfica de 15–20s (REI-D-010), que permanece separada.

## Objetivo e escopo
Validar consistência de identidade, mobilidade natural, articulação e sincronização com áudio original em um close frontal, sem cenário elaborado, câmera móvel ou outras personagens. Referências oficiais: SK-V04 (estrutura), ANIME-V02, COR-V01 (matriz facial colorida), BODY-V01, MODEL-V01, FACE-V01, EXPR-V02, VIS-V02. Usar os quatro painéis não alterados de EXPR-V01 como fontes literais se necessário, e os dois corrigidos de EXPR-V02; dez visemas de VIS-V01 + M/B/P e L/T/D/N de VIS-V02. Não redesenhar a face a cada quadro. Priorizar feições, nariz, olhos, queixo, bigode característico e sorriso.

## Pré-requisitos
- Silas deve transferir as imagens aprovadas por canal privado, com nomes, identificação de versão e SHA-256; conferir presença, resolução e hashes, verificar `git check-ignore` antes de qualquer commit. Sugestão: `references/private/filipe/approved/` (protegido pelo .gitignore). Não copiar as imagens para o GitHub público. Originais intactos; usar cópias locais de trabalho.
- Claude verifica ambiente real (MX550 2 GB VRAM, CPU, RAM e disco), ferramentas já instaladas (Python 3.11, numpy/OpenCV/Pillow, FFmpeg, versão do SO), licenças e custos. Sem dependência generativa de GPU, sem instalação/serviço pago sem autorização.
- Escolher trecho original de 6–8s somente após escuta/validação da pronúncia, letra, volume e dinâmica, idealmente com variação de emoção e vogais sustentadas. Nenhum trecho exato selecionado neste plano; não inferir do volume da mix sozinho.
- Silas aprovou o planejamento em REI-D-025, mas a execução exige autorização separada após auditoria. ZIP privado preparado e verificado; importação local ainda pendente.

## Rota técnica proposta (a avaliar pelo Claude)
Rig 2D por camadas, com uma única cabeça-base, zonas editáveis para pálpebras, pupilas, sobrancelhas, lábios/interior da boca, mandíbula e bigode. Camadas e máscaras preservam áreas fixas; deformações locais e controladas; interpolação de poses-chave na CPU via ferramentas existentes (Python/OpenCV/Pillow, FFmpeg). Separar abertura da mandíbula, forma labial e intensidade de expressão; combinar camadas com limites de deformação e recorte para não duplicar linhas, nem deixar manchas/partes flutuantes. Movimento de cabeça inicialmente mínimo no plano 2D; não simular rotação grande via escala ou warp. Se este caminho não atingir qualidade suficiente, propor alternativas de rig/desenho 2D e discutir dependências ou custo com Silas antes de instalar; não assumir software definitivo. Não gerar vídeo por IA quadro a quadro no primeiro teste. Não modificar ou substituir áudio original, nenhuma música nova.

## Provas propostas (isoladas, sequenciais)
| Teste | Duração | Conteúdo | Entrega |
|---|---|---|---|
| A — Naturalidade | 3–4s | repouso, piscada, olhos, sobrancelhas, sorriso discreto/retorno; pequeno movimento de cabeça | vídeo mudo |
| B — Articulação | 4–5s | transições controladas entre repouso, M/B/P, F/V, A, I, Ó/U e L; observar mandíbula, dentes e bigode; testar fechamento e abertura sem rasgos | vídeo mudo + sequência de poses |
| C — Canto | 6–8s | trecho autorizado do vídeo original, com marcação de fonemas e duração de vogais por revisão humana; intensidade e emoção conforme mapa do trecho; não usar apenas amplitude da mix | vídeo com o trecho original autorizado e a tabela de poses/timecodes local |
Aprovar A antes de B e B antes de C; não estender o escopo sem autorização. Proposta de render: 1280×720, 24 fps de prévia; se aprovada e viável, mesma sequência em 1920×1080 a 24 fps (sem concluir que a escolha é definitiva para o clipe). Usar quadro único como matriz e movimentos suaves, não trocar rostos ao alterar visemas.

## Critérios de aceitação propostos
1. Identidade (obrigatório): Silas reconhece Filipe em repouso, sorriso e canto e no quadro congelado; sem mudança de desenho, idade, proporção do queixo, nariz, cabelo, bigode ou olhos a cada pose. Comparação lado a lado com COR-V01/EXPR/VIS; precisão de pixel não é exigida nas áreas animadas; examinar áreas fixas.
2. Naturalidade: sem tremulação, boca deslocada, rasgos, esticamento de bigode, dentes soltos, duplicação de linhas, piscadas mecânicas, sorriso genérico ou expressão de raiva involuntária.
3. Articulação: fechamentos M/B/P nítidos, F/V compatível, distinção das vogais, L coerente com alvéolos; vogais prolongadas não repetem ciclos arbitrários. Adequar língua de T/D/N conforme contexto.
4. Sincronização: conferir manualmente pontos de fechamento/abertura e vogais sustentadas contra o áudio local; meta inicial de até 2 quadros (aprox. 83 ms a 24 fps) nos pontos fáceis de validar, tolerância artística e coarticulação documentadas; não confundir resultado estimado com validação auditiva. Não modificar/regravar/gerar a música.
5. Interpretação: emoção e nível do mapa anotados por segmento; transições suaves. Não aumentar volume facial só por amplitude instrumental.
6. Viabilidade: registrar CPU/RAM/VRAM quando mensurável, duração da renderização, resolução, fps, dependências e custo adicional (meta R$ 0), bugs/limitações e alternativa se a qualidade não atingir a meta.
7. Revisão: ver vídeo na velocidade normal e inspecionar quadros críticos. Entregar original de trabalho e saídas apenas por canal privado. Nenhuma publicação de imagens, áudio ou vídeo protegido.

## Entrega esperada do Claude (antes de execução)
Auditoria breve de viabilidade da rota CPU, alternativa se insuficiente, estimativa de tempo/trabalho, confirmação dos arquivos e proposta de trecho com justificativa após escuta; indicar requisitos/instalações se indispensáveis e aguardar autorização. Depois de execução autorizada, relatório com critérios aprovado/pendente, comparativos privados, tempo medido de processamento e bloqueios. ChatGPT avalia direção artística, Silas aprova. Não iniciar prova de conceito integral, outros músicos, storyboard completo ou rig definitivo a partir desta aprovação de planejamento.
