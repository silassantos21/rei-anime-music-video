"""
Analise basica de audio (energia RMS + estimativa de BPM) usando apenas
a biblioteca padrao do Python (wave) e numpy, sem dependencias externas.

Uso:
    python scripts/analise_audio.py <caminho_wav>

Gera:
    - Envelope de energia RMS por janela de tempo (impresso em stdout / CSV opcional)
    - Estimativa de BPM por autocorrelacao do envelope de energia

Esta e uma ferramenta de ESTIMATIVA ALGORITMICA. Os resultados nao substituem
validacao auditiva humana e devem ser tratados como hipoteses sujeitas a
confirmacao, conforme REI-D e as diretrizes de governanca do projeto.
"""
import sys
import wave
import csv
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

    audio = np.frombuffer(dados, dtype=np.int16).astype(np.float32)
    if n_canais == 2:
        audio = audio.reshape(-1, 2).mean(axis=1)
    return audio, taxa


def envelope_rms(audio, taxa, janela_s=0.1):
    tam_janela = int(taxa * janela_s)
    n_janelas = len(audio) // tam_janela
    envelope = np.zeros(n_janelas, dtype=np.float32)
    for i in range(n_janelas):
        trecho = audio[i * tam_janela:(i + 1) * tam_janela]
        envelope[i] = np.sqrt(np.mean(trecho.astype(np.float64) ** 2))
    tempos = np.arange(n_janelas) * janela_s
    return tempos, envelope


def estimar_bpm(envelope, janela_s, bpm_min=60, bpm_max=180):
    # Novidade (diferenca positiva) do envelope de energia -> funcao de deteccao de onset
    novidade = np.diff(envelope)
    novidade[novidade < 0] = 0

    # Remove media para autocorrelacao
    sinal = novidade - novidade.mean()

    autocorr = np.correlate(sinal, sinal, mode="full")
    autocorr = autocorr[len(autocorr) // 2:]

    lag_min = int(60.0 / bpm_max / janela_s)
    lag_max = int(60.0 / bpm_min / janela_s)
    lag_max = min(lag_max, len(autocorr) - 1)

    if lag_min >= lag_max:
        return None, None

    trecho = autocorr[lag_min:lag_max]
    lag_pico = np.argmax(trecho) + lag_min
    periodo_s = lag_pico * janela_s
    bpm = 60.0 / periodo_s if periodo_s > 0 else None
    confianca = float(trecho.max() / (autocorr[0] + 1e-9)) if autocorr[0] != 0 else 0.0
    return bpm, confianca


def main():
    if len(sys.argv) < 2:
        print("Uso: python analise_audio.py <caminho_wav> [saida_csv]")
        sys.exit(1)

    caminho = sys.argv[1]
    saida_csv = sys.argv[2] if len(sys.argv) > 2 else None

    audio, taxa = carregar_wav_mono(caminho)
    duracao_s = len(audio) / taxa
    print(f"Taxa de amostragem: {taxa} Hz")
    print(f"Duracao (amostras/taxa): {duracao_s:.3f} s")

    janela_s = 0.1
    tempos, envelope = envelope_rms(audio, taxa, janela_s)

    bpm, confianca = estimar_bpm(envelope, janela_s)
    print(f"[ESTIMATIVA ALGORITMICA] BPM estimado (autocorrelacao do envelope de energia): "
          f"{bpm:.1f}" if bpm else "BPM nao determinado")
    print(f"[ESTIMATIVA ALGORITMICA] Confianca relativa do pico de autocorrelacao: {confianca:.3f}")

    # Picos de energia (regioes de maior intensidade) - normaliza 0-1
    env_norm = envelope / (envelope.max() + 1e-9)
    limiar_alta_intensidade = 0.55
    em_regiao = False
    regioes = []
    inicio = None
    for t, e in zip(tempos, env_norm):
        if e >= limiar_alta_intensidade and not em_regiao:
            inicio = t
            em_regiao = True
        elif e < limiar_alta_intensidade and em_regiao:
            regioes.append((inicio, t))
            em_regiao = False
    if em_regiao:
        regioes.append((inicio, tempos[-1]))

    # Funde regioes muito proximas (<2s de intervalo) para reduzir ruido
    regioes_fundidas = []
    for r in regioes:
        if regioes_fundidas and r[0] - regioes_fundidas[-1][1] < 2.0:
            regioes_fundidas[-1] = (regioes_fundidas[-1][0], r[1])
        else:
            regioes_fundidas.append(r)

    print(f"\n[ESTIMATIVA ALGORITMICA] Regioes de maior energia/intensidade "
          f"(limiar={limiar_alta_intensidade}, >= 2s cada):")
    for inicio, fim in regioes_fundidas:
        if fim - inicio >= 1.0:
            print(f"  {inicio:7.2f}s -> {fim:7.2f}s  (duracao {fim - inicio:5.2f}s)")

    if saida_csv:
        with open(saida_csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["tempo_s", "rms_normalizado"])
            for t, e in zip(tempos, env_norm):
                writer.writerow([f"{t:.2f}", f"{e:.4f}"])
        print(f"\nEnvelope completo salvo em: {saida_csv}")


if __name__ == "__main__":
    main()
