"""Gera a narração a partir de narracao.json e monta o vídeo final.

1. Edite narracao.json (voz, velocidade, tom e o texto de cada fala).
2. Rode:  python gerar_narracao.py
   (ou, no VS Code, Ctrl+Shift+B)

Resultado: foxify-reels-barbearia-narrado.mp4
Se uma fala não couber no tempo dela, ela é acelerada um pouco (até 1,3x) e o script avisa.
Se a última fala passar de 42 s, o quadro final fica parado pelo tempo que faltar.
"""
import asyncio, json, subprocess, sys
from pathlib import Path

try:
    import edge_tts
except ImportError:
    sys.exit("Falta o edge-tts. Rode:  pip install edge-tts")

D = Path(__file__).parent
CFG = json.loads((D / "narracao.json").read_text(encoding="utf-8"))
VIDEO = D / "foxify-reels-barbearia.mp4"          # animação sem som (gerada por renderizar_video.js)
SAIDA = D / "foxify-reels-barbearia-narrado.mp4"
PASTA_VOZ = D / "voz"
DUR_VIDEO = 42.0


async def gerar_vozes(falas):
    PASTA_VOZ.mkdir(exist_ok=True)
    arquivos = []
    for n, f in enumerate(falas, start=1):
        arq = PASTA_VOZ / f"{n:02d}.mp3"
        com = edge_tts.Communicate(
            f["texto"], CFG["voz"],
            rate=f.get("velocidade", CFG.get("velocidade", "+0%")),
            pitch=f.get("tom", CFG.get("tom", "+0Hz")),
        )
        await com.save(str(arq))
        arquivos.append(arq)
    return arquivos


def duracao(arq):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arq)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def mixar(falas, arquivos):
    entradas, filtros, rotulos = ["-i", str(VIDEO)], [], []
    for n, (f, arq) in enumerate(zip(falas, arquivos), start=1):
        d, espaco = duracao(arq), f["fim"] - f["inicio"]
        acel = min(max(d / espaco, 1.0), 1.3)
        aviso = ""
        if d / acel > espaco + 0.05:
            aviso = "  <- NÃO CABE: encurte o texto, aumente a velocidade ou o 'fim'"
        elif acel > 1.0:
            aviso = f"  (acelerada {acel:.2f}x para caber)"
        print(f"fala {n}: {d:.1f}s no espaço de {espaco:.1f}s{aviso}")
        entradas += ["-i", str(arq)]
        ms = int(f["inicio"] * 1000)
        filtros.append(f"[{n}:a]aresample=44100,aformat=channel_layouts=stereo,atempo={acel:.3f},adelay={ms}|{ms}[a{n}]")
        rotulos.append(f"[a{n}]")
    total = max(DUR_VIDEO, max(f["fim"] for f in falas) + 0.3)
    filtros.append(f"[0:v]tpad=stop_mode=clone:stop_duration={total - DUR_VIDEO:.2f}[v]")
    filtros.append("".join(rotulos) + f"amix=inputs={len(rotulos)}:normalize=0,apad,atrim=0:{total:.2f},"
                   "loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *entradas, "-filter_complex", ";".join(filtros),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{total:.2f}", str(SAIDA)],
                   check=True)
    print(f"\nPronto: {SAIDA.name} ({total:.1f}s)")


if __name__ == "__main__":
    if not VIDEO.exists():
        sys.exit(f"Não achei {VIDEO.name}. Rode antes:  node renderizar_video.js")
    falas = CFG["falas"]
    print(f"Voz: {CFG['voz']}  ·  velocidade {CFG.get('velocidade')}  ·  tom {CFG.get('tom')}\n")
    mixar(falas, asyncio.run(gerar_vozes(falas)))
