"""
Monta docs/MAPA_MUSICAL.json combinando:
  - Segmentacao por energia RMS + densidade de cortes (medido/estimado na
    primeira passagem da Etapa 01).
  - Candidatos de BPM e eventos de transiente/crescendo (analise_musical_avancada.py).
  - Sinal de presenca vocal por segmento, a partir da transcricao Whisper
    (analisa_transcricao_whisper.py) - OPCIONAL, usado se o arquivo existir.
  - Referencias de bloco de letra (docs/BLOCOS_LETRA_REF.md), como HIPOTESE,
    nunca como confirmacao.

Nao reproduz letra, audio, video nem transcricao integral no arquivo de
saida publicado no repositorio - apenas identificadores de bloco e dados
numericos/metadados.

Uso:
    python scripts/gerar_mapa_musical.py <analise_avancada_json> [transcricao_analisada_json] <saida_json>
"""
import sys
import json

SEGMENTOS_BASE = [
    {
        "id": "S01", "inicio_s": 0.00, "fim_s": 0.99,
        "secao_musical_hipotese": "silencio_inicial",
        "blocos_letra_hipotese": [],
        "intensidade_relativa": "silencio_medido",
        "metodo_identificacao": ["ffmpeg_silencedetect"],
        "nivel_confianca": "alta",
        "validacao_humana_necessaria": False,
        "observacao": "Silencio medido (abertura/contagem).",
    },
    {
        "id": "S02", "inicio_s": 0.99, "fim_s": 28.30,
        "secao_musical_hipotese": "introducao_e_primeira_estrofe",
        "blocos_letra_hipotese": ["L-ABERTURA"],
        "intensidade_relativa": "crescente_abaixo_do_limiar_alto",
        "metodo_identificacao": ["envelope_rms", "densidade_de_cortes"],
        "nivel_confianca": "baixa",
        "validacao_humana_necessaria": True,
        "observacao": "Energia abaixo do limiar alto; densidade de cortes 0,40/s.",
    },
    {
        "id": "S03", "inicio_s": 28.30, "fim_s": 96.50,
        "secao_musical_hipotese": "estrofes_2_3_e_primeiro_refrao",
        "blocos_letra_hipotese": ["L-VEU-1", "L-PEDRA-1", "L-REFRAO-1", "L-REFRAO-2"],
        "intensidade_relativa": "alta_bloco_1",
        "metodo_identificacao": ["envelope_rms", "densidade_de_cortes"],
        "nivel_confianca": "baixa",
        "validacao_humana_necessaria": True,
        "observacao": "Bloco sustentado de alta energia; densidade de cortes 0,54/s.",
    },
    {
        "id": "S04", "inicio_s": 96.50, "fim_s": 104.40,
        "secao_musical_hipotese": "transicao_curta",
        "blocos_letra_hipotese": [],
        "intensidade_relativa": "dip_curto",
        "metodo_identificacao": ["envelope_rms", "densidade_de_cortes"],
        "nivel_confianca": "baixa",
        "validacao_humana_necessaria": True,
        "observacao": "Queda breve de energia sonora; edicao permanece rapida (0,63 cortes/s).",
    },
    {
        "id": "S05", "inicio_s": 104.40, "fim_s": 170.30,
        "secao_musical_hipotese": "retorno_estrofes_e_segundo_refrao",
        "blocos_letra_hipotese": ["L-VEU-2", "L-PEDRA-2", "L-REFRAO-3", "L-REFRAO-4"],
        "intensidade_relativa": "alta_bloco_2",
        "metodo_identificacao": ["envelope_rms", "densidade_de_cortes"],
        "nivel_confianca": "baixa",
        "validacao_humana_necessaria": True,
        "observacao": "Bloco sustentado de alta energia; densidade de cortes 0,58/s.",
    },
    {
        "id": "S06", "inicio_s": 170.30, "fim_s": 202.70,
        "secao_musical_hipotese": "possivel_ponte_ou_respiro",
        "blocos_letra_hipotese": [],
        "intensidade_relativa": "dip_longo",
        "metodo_identificacao": ["envelope_rms", "densidade_de_cortes"],
        "nivel_confianca": "media",
        "validacao_humana_necessaria": True,
        "observacao": ("Unica regiao com queda simultanea de energia sonora E de ritmo de "
                       "corte (0,31 cortes/s) - indicio mais forte de secao contrastante, "
                       "ainda nao confirmado por conteudo lirico."),
    },
    {
        "id": "S07", "inicio_s": 202.70, "fim_s": 265.20,
        "secao_musical_hipotese": "ponte_e_refrao_final",
        "blocos_letra_hipotese": ["L-PONTE-1", "L-PONTE-2", "L-PONTE-3", "L-REFRAO-5", "L-REFRAO-6"],
        "intensidade_relativa": "alta_bloco_3_climax",
        "metodo_identificacao": ["envelope_rms", "densidade_de_cortes", "deteccao_de_crescendo"],
        "nivel_confianca": "baixa",
        "validacao_humana_necessaria": True,
        "observacao": ("Bloco de maior duracao acima do limiar; crescendo detectado "
                       "imediatamente antes (200,0-204,9s), consistente com transicao para climax."),
    },
    {
        "id": "S08", "inicio_s": 265.20, "fim_s": 267.63,
        "secao_musical_hipotese": "encerramento",
        "blocos_letra_hipotese": [],
        "intensidade_relativa": "silencio_medido",
        "metodo_identificacao": ["ffmpeg_silencedetect"],
        "nivel_confianca": "alta",
        "validacao_humana_necessaria": False,
        "observacao": "Fade-out medido.",
    },
]


def main():
    if len(sys.argv) < 3:
        print("Uso: python gerar_mapa_musical.py <analise_avancada_json> [transcricao_analisada_json] <saida_json>")
        sys.exit(1)

    caminho_avancada = sys.argv[1]
    if len(sys.argv) == 4:
        caminho_transcricao = sys.argv[2]
        caminho_saida = sys.argv[3]
    else:
        caminho_transcricao = None
        caminho_saida = sys.argv[2]

    with open(caminho_avancada, encoding="utf-8") as f:
        avancada = json.load(f)

    transientes = avancada["transientes_relevantes"]
    crescendos = avancada["crescendos_candidatos"]

    segmentos = [dict(s) for s in SEGMENTOS_BASE]
    for seg in segmentos:
        seg["eventos_sonoros_relevantes"] = {
            "n_transientes_espectrais": sum(
                1 for t in transientes if seg["inicio_s"] <= t["tempo_s"] < seg["fim_s"]
            ),
            "crescendo_candidato": [
                c for c in crescendos if seg["inicio_s"] <= c["inicio_s"] < seg["fim_s"]
            ],
        }
        seg["instrumentacao_identificada"] = {
            "metodo": "inspecao_visual_de_quadros_amostrados",
            "observado": ["piano_de_cauda", "guitarra_eletrica_semi_acustica", "violao"],
            "confianca": "media_visual_nao_auditiva",
        }

    presenca_vocal = None
    if caminho_transcricao:
        try:
            with open(caminho_transcricao, encoding="utf-8") as f:
                transcricao = json.load(f)
            for seg in segmentos:
                segs_whisper = [
                    s for s in transcricao["segmentos"]
                    if s["inicio_s"] < seg["fim_s"] and s["fim_s"] > seg["inicio_s"]
                ]
                com_voz = sum(1 for s in segs_whisper if not s["tag_apenas_musica"])
                seg["sinal_presenca_vocal_whisper"] = {
                    "segmentos_whisper_sobrepostos": len(segs_whisper),
                    "com_voz_reconhecida": com_voz,
                    "apenas_tag_musica": len(segs_whisper) - com_voz,
                    "aviso": "Sinal de presenca vocal, NAO conteudo lirico confiavel.",
                }
            presenca_vocal = True
        except FileNotFoundError:
            pass

    resultado = {
        "fonte": "Ele é Rei - Filipe Marques (videoclipe original, uso como referencia local de producao)",
        "duracao_total_s": avancada["duracao_s"],
        "bpm_candidatos_algoritmicos": avancada["bpm_candidatos"],
        "bpm_nota": ("Multiplos candidatos refletem ambiguidade de tempo simples/dobrado, "
                     "comum em baladas. Maior confianca relativa: ~58 BPM (fundamental) e "
                     "~117-120 BPM (dobro) - ambos consistentes entre os dois metodos de "
                     "estimativa aplicados nesta etapa. PENDENTE de confirmacao auditiva."),
        "segmentos": segmentos,
        "metodologia": {
            "ferramentas": ["FFprobe", "FFmpeg (scene, silencedetect, whisper filter)", "numpy (STFT, fluxo espectral, autocorrelacao)"],
            "separacao_de_fontes_de_audio": False,
            "transcricao_automatica_usada": presenca_vocal is True,
        },
        "aviso_geral": ("Documento gerado por analise automatizada. Todos os campos de "
                        "hipotese/secao musical/bloco de letra sao estimativas sujeitas a "
                        "validacao auditiva humana, conforme docs/MAPA_MUSICAL_PRELIMINAR.md."),
    }

    with open(caminho_saida, "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)
    print(f"Mapa musical estruturado salvo em: {caminho_saida}")


if __name__ == "__main__":
    main()
