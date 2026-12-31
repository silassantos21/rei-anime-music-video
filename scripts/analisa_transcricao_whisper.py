"""
Analisa a saida SRT do filtro `whisper` do FFmpeg (whisper.cpp) para dois fins:

1. Detectar presenca vocal por segmento: o whisper.cpp frequentemente emite
   tags como "[Musica]"/"[MUSICA]"/"[Music]" ou similares quando reconhece
   apenas instrumental, sem fala/canto inteligivel. A PRESENCA dessas tags
   (independente do CONTEUDO textual, que pode estar incorreto) e um sinal
   mais confiavel do que a transcricao literal, pois nao depende de o
   Whisper acertar as palavras cantadas - apenas de distinguir voz de
   instrumental puro.

2. Listar os segmentos com texto (mesmo que impreciso) e seus timecodes,
   para apoiar (nao substituir) a validacao auditiva humana.

Isto e uma FERRAMENTA AUXILIAR. O conteudo textual do Whisper para musica
cantada e conhecidamente impreciso e NAO deve ser tratado como transcricao
definitiva nem substituir a letra original fornecida pelo usuario.

Uso:
    python scripts/analisa_transcricao_whisper.py <caminho_srt> [saida_json]
"""
import sys
import re
import json

TAGS_MUSICA = {
    "[música]", "[musica]", "[música]", "[music]", "♪ música ♪", "♪ musica ♪",
    "[instrumental]", "(música)", "(musica)",
}


def parse_srt(caminho):
    with open(caminho, encoding="utf-8") as f:
        conteudo = f.read()

    blocos = re.split(r"\n\s*\n", conteudo.strip())
    segmentos = []
    padrao_tempo = re.compile(
        r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})"
    )

    def para_segundos(h, m, s, ms):
        return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0

    for bloco in blocos:
        linhas = bloco.strip().splitlines()
        if len(linhas) < 2:
            continue
        m = padrao_tempo.search(linhas[1]) if not padrao_tempo.search(linhas[0]) else padrao_tempo.search(linhas[0])
        idx_tempo = 1 if padrao_tempo.search(linhas[1]) else 0
        m = padrao_tempo.search(linhas[idx_tempo])
        if not m:
            continue
        inicio = para_segundos(*m.groups()[0:4])
        fim = para_segundos(*m.groups()[4:8])
        texto = " ".join(linhas[idx_tempo + 1:]).strip()
        segmentos.append({"inicio_s": round(inicio, 3), "fim_s": round(fim, 3), "texto": texto})
    return segmentos


def eh_tag_musica(texto):
    t = texto.strip().lower()
    t = t.replace("♪", "").strip()
    for tag in TAGS_MUSICA:
        if tag.strip("♪ ").strip("[]()") in t:
            return True
    return t in ("", "música", "musica")


def main():
    if len(sys.argv) < 2:
        print("Uso: python analisa_transcricao_whisper.py <caminho_srt> [saida_json]")
        sys.exit(1)

    caminho = sys.argv[1]
    saida_json = sys.argv[2] if len(sys.argv) > 2 else None

    segmentos = parse_srt(caminho)
    for seg in segmentos:
        seg["tag_apenas_musica"] = eh_tag_musica(seg["texto"])

    total = len(segmentos)
    com_voz = sum(1 for s in segmentos if not s["tag_apenas_musica"])
    print(f"[MEDIDO] Total de segmentos no SRT: {total}")
    print(f"[ESTIMATIVA ALGORITMICA - sinal de presenca vocal] Segmentos com fala/canto "
          f"reconhecido (nao-tag-musica): {com_voz} | Apenas tag de musica/instrumental: {total - com_voz}")

    print("\n[ESTIMATIVA ALGORITMICA] Primeira transicao instrumental -> vocal detectada:")
    for i, s in enumerate(segmentos):
        if not s["tag_apenas_musica"]:
            print(f"  Primeiro segmento com voz reconhecida: {s['inicio_s']}s -> {s['fim_s']}s "
                  f"(texto bruto, BAIXA CONFIANCA: \"{s['texto']}\")")
            break
    else:
        print("  Nenhum segmento com voz reconhecida encontrado.")

    if saida_json:
        with open(saida_json, "w", encoding="utf-8") as f:
            json.dump({
                "total_segmentos": total,
                "segmentos_com_voz_reconhecida": com_voz,
                "segmentos_apenas_tag_musica": total - com_voz,
                "segmentos": segmentos,
                "aviso": ("Conteudo textual (campo 'texto') e transcricao automatica de BAIXA "
                          "CONFIANCA para trechos cantados. Usar apenas o campo 'tag_apenas_musica' "
                          "como sinal de presenca/ausencia vocal; nao usar o texto como letra "
                          "definitiva. Requer validacao auditiva humana."),
            }, f, ensure_ascii=False, indent=2)
        print(f"\nResultado completo salvo em: {saida_json}")


if __name__ == "__main__":
    main()
