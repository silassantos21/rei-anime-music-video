"""
Analise musical avancada (Etapa 01 - complementacao) usando apenas a
biblioteca padrao do Python (wave) e numpy, sem dependencias externas novas.

Justificativa para NAO instalar bibliotecas adicionais (ex.: librosa):
numpy ja permite implementar STFT, fluxo espectral (spectral flux) e
centroide espectral - tecnicas padrao de deteccao de onset e tempo - com
controle total sobre o algoritmo e sem aumentar a superficie de dependencias
do projeto. Isso atende a diretriz de instalar bibliotecas apenas quando
"estritamente necessarias".

Gera, a partir do WAV de trabalho:
  - Envelope de fluxo espectral (onset strength) via STFT
  - Candidatos de BPM por autocorrelacao do fluxo espectral, incluindo
    interpretacoes de tempo simples e dobrado/metade
  - Lista de transientes relevantes (picos de fluxo espectral acima de limiar)
  - Centroide espectral ao longo do tempo (proxy de "brilho" timbrico)
  - Segmentacao por energia RMS (reaproveitada de analise_audio.py)

Todos os resultados sao ESTIMATIVAS ALGORITMICAS. Nao substituem validacao
auditiva humana.

Uso:
    python scripts/analise_musical_avancada.py <caminho_wav> [saida_json]
"""
import sys
import json
import wave
import numpy as np


def carregar_wav_mono(caminho):
    with wave.open(caminho, "rb") as wf:
        n_canais = wf.getnchannels()
        taxa = wf.getframerate()
        n_frames = wf.getnframes()
        largura = wf.getsampwidth()
        dados = wf.readframes(n_frames)
    if largura != 2:
        raise ValueError(f"Esperado PCM 16-bit, encontrado {largura * 8}-bit")
    audio = np.frombuffer(dados, dtype=np.int16).astype(np.float32) / 32768.0
    if n_canais == 2:
        audio = audio.reshape(-1, 2).mean(axis=1)
    return audio, taxa


def stft(audio, tam_frame=2048, hop=512):
    janela = np.hanning(tam_frame)
    n_frames = 1 + (len(audio) - tam_frame) // hop
    espectro = np.empty((n_frames, tam_frame // 2 + 1), dtype=np.float32)
    for i in range(n_frames):
        trecho = audio[i * hop: i * hop + tam_frame] * janela
        mag = np.abs(np.fft.rfft(trecho))
        espectro[i] = mag
    return espectro


def fluxo_espectral(espectro):
    diff = np.diff(espectro, axis=0)
    diff[diff < 0] = 0
    fluxo = diff.sum(axis=1)
    return np.concatenate([[0.0], fluxo])


def centroide_espectral(espectro, taxa, tam_frame):
    freqs = np.fft.rfftfreq(tam_frame, d=1.0 / taxa)
    soma_mag = espectro.sum(axis=1) + 1e-9
    centroide = (espectro * freqs[None, :]).sum(axis=1) / soma_mag
    return centroide


def candidatos_bpm(fluxo, hop_s, bpm_min=50, bpm_max=200):
    sinal = fluxo - fluxo.mean()
    autocorr = np.correlate(sinal, sinal, mode="full")
    autocorr = autocorr[len(autocorr) // 2:]
    lag_min = max(1, int(60.0 / bpm_max / hop_s))
    lag_max = min(len(autocorr) - 1, int(60.0 / bpm_min / hop_s))

    candidatos = []
    trecho = autocorr[lag_min:lag_max]
    if len(trecho) == 0:
        return candidatos
    # Top 5 picos locais da autocorrelacao
    ordem = np.argsort(trecho)[::-1]
    usados = set()
    for idx in ordem:
        lag = idx + lag_min
        if any(abs(lag - u) < 3 for u in usados):
            continue
        usados.add(lag)
        periodo_s = lag * hop_s
        bpm = 60.0 / periodo_s if periodo_s > 0 else None
        confianca = float(trecho[idx] / (autocorr[0] + 1e-9))
        candidatos.append({"bpm": round(bpm, 1), "confianca_relativa": round(confianca, 4)})
        if len(candidatos) >= 5:
            break
    return candidatos


def transientes_relevantes(fluxo, hop_s, limiar_desvio=2.5, min_intervalo_s=0.15):
    media, desvio = fluxo.mean(), fluxo.std()
    limiar = media + limiar_desvio * desvio
    eventos = []
    ultimo_t = -999
    for i, v in enumerate(fluxo):
        t = i * hop_s
        if v >= limiar and (t - ultimo_t) >= min_intervalo_s:
            eventos.append({"tempo_s": round(t, 3), "forca": round(float(v), 2)})
            ultimo_t = t
    return eventos


def envelope_rms(audio, taxa, janela_s=0.1):
    tam_janela = int(taxa * janela_s)
    n_janelas = len(audio) // tam_janela
    envelope = np.zeros(n_janelas, dtype=np.float32)
    for i in range(n_janelas):
        trecho = audio[i * tam_janela:(i + 1) * tam_janela]
        envelope[i] = np.sqrt(np.mean(trecho.astype(np.float64) ** 2))
    tempos = np.arange(n_janelas) * janela_s
    return tempos, envelope


def main():
    if len(sys.argv) < 2:
        print("Uso: python analise_musical_avancada.py <caminho_wav> [saida_json]")
        sys.exit(1)

    caminho = sys.argv[1]
    saida_json = sys.argv[2] if len(sys.argv) > 2 else None

    audio, taxa = carregar_wav_mono(caminho)
    duracao_s = len(audio) / taxa

    tam_frame = 2048
    hop = 512
    hop_s = hop / taxa

    print(f"[MEDIDO] Taxa de amostragem: {taxa} Hz | Duracao: {duracao_s:.3f}s")
    print(f"[MEDIDO] STFT: frame={tam_frame} ({tam_frame/taxa*1000:.1f}ms) hop={hop} ({hop_s*1000:.2f}ms)")

    espectro = stft(audio, tam_frame, hop)
    fluxo = fluxo_espectral(espectro)
    centroide = centroide_espectral(espectro, taxa, tam_frame)

    print("\n[ESTIMATIVA ALGORITMICA] Candidatos de BPM (fluxo espectral + autocorrelacao):")
    candidatos = candidatos_bpm(fluxo, hop_s)
    for c in candidatos:
        print(f"  BPM={c['bpm']:6.1f}  confianca_relativa={c['confianca_relativa']:.4f}")
    print("  Nota: candidatos proximos entre si por fator 2x ou 0.5x indicam")
    print("  ambiguidade de tempo simples/dobrado - comum em baladas. Validar")
    print("  auditivamente qual se alinha a pulsacao sentida da musica.")

    print("\n[ESTIMATIVA ALGORITMICA] Transientes relevantes (picos de fluxo espectral, "
          "limiar=media+2.5*desvio):")
    eventos = transientes_relevantes(fluxo, hop_s)
    print(f"  Total de eventos detectados: {len(eventos)}")
    for e in eventos[:30]:
        print(f"    {e['tempo_s']:7.2f}s  forca={e['forca']:.1f}")
    if len(eventos) > 30:
        print(f"    ... (+{len(eventos) - 30} eventos adicionais no JSON de saida)")
    print("  Nota: 'transiente relevante' = pico abrupto de energia espectral.")
    print("  NAO confirma isoladamente virada de bateria, entrada de instrumento")
    print("  especifico ou qualquer evento musical nomeado - requer validacao auditiva.")

    tempos_rms, env_rms = envelope_rms(audio, taxa, 0.1)
    env_norm = env_rms / (env_rms.max() + 1e-9)

    # Tendencia de crescimento sustentado (proxy de "crescendo"): regressao linear
    # movel em janelas de 5s sobre o envelope RMS normalizado.
    janela_crescendo_s = 5.0
    passo = max(1, int(janela_crescendo_s / 0.1))
    crescendos = []
    for i in range(0, len(env_norm) - passo, passo // 2 or 1):
        bloco = env_norm[i:i + passo]
        if len(bloco) < passo:
            continue
        x = np.arange(len(bloco))
        inclinacao = np.polyfit(x, bloco, 1)[0]
        if inclinacao > 0.01:  # limiar empirico de subida sustentada
            crescendos.append({
                "inicio_s": round(tempos_rms[i], 2),
                "fim_s": round(tempos_rms[i + passo - 1], 2),
                "inclinacao_normalizada": round(float(inclinacao), 4),
            })
    print(f"\n[ESTIMATIVA ALGORITMICA] Janelas com subida sustentada de energia "
          f"(candidatos a 'crescendo'): {len(crescendos)} encontradas")
    for c in crescendos:
        print(f"  {c['inicio_s']:7.2f}s -> {c['fim_s']:7.2f}s  inclinacao={c['inclinacao_normalizada']}")

    resultado = {
        "duracao_s": round(duracao_s, 3),
        "taxa_hz": taxa,
        "stft": {"tam_frame": tam_frame, "hop": hop, "hop_s": round(hop_s, 5)},
        "bpm_candidatos": candidatos,
        "transientes_relevantes": eventos,
        "crescendos_candidatos": crescendos,
        "centroide_espectral_resumo": {
            "media_hz": round(float(centroide.mean()), 1),
            "min_hz": round(float(centroide.min()), 1),
            "max_hz": round(float(centroide.max()), 1),
        },
        "metodo": "fluxo espectral (STFT, numpy) + autocorrelacao; sem separacao de fontes",
        "aviso": "Estimativas algoritmicas. Nao substituem validacao auditiva humana.",
    }

    if saida_json:
        with open(saida_json, "w", encoding="utf-8") as f:
            json.dump(resultado, f, ensure_ascii=False, indent=2)
        print(f"\nResultado completo salvo em: {saida_json}")


if __name__ == "__main__":
    main()
