# Reels Foxify · Barbearia

Abra **esta pasta** no VS Code (`Arquivo › Abrir Pasta…` → `reels-foxify`).

| Arquivo | Para que serve |
|---|---|
| `narracao.json` | **Texto e voz** da narração |
| `barbearia-reels.html` | **Animação**: legendas na tela, cores, tempos |
| `foxify-reels-barbearia-narrado.mp4` | **Vídeo final** (o que vai pro Instagram) |
| `foxify-reels-barbearia.mp4` | Animação sem som (base do vídeo final) |

---

## 1. Mudar o que a voz fala (ou a voz)

Edite `narracao.json` e aperte **Ctrl+Shift+B**. Em alguns segundos o vídeo final é refeito.

- **`voz`**: troque por uma das vozes listadas em `_vozes_disponiveis`.
- **`velocidade`**: `"+0%"` é o normal, `"-10%"` fala mais devagar e `"+15%"` mais rápido.
- **`tom`**: `"+10Hz"` deixa a voz mais aguda/animada e `"-5Hz"` mais grave/séria.
- **`texto`**: o que é falado. A pontuação muda a entonação:
  - `...` faz uma pausa
  - `!` deixa animado/afirmativo
  - `?` vira pergunta
- **`inicio` / `fim`**: em que segundo do vídeo a fala acontece. As cenas são:

  | Cena | Tempo |
  |---|---|
  | 1 · O problema | 0–6 s |
  | 2 · A conta | 6–14 s |
  | 3 · A virada | 14–18 s |
  | 4 · Bastidores | 18–28 s |
  | 5 · Antes e depois | 28–36 s |
  | 6 · Chamada final | 36–42 s |

- Uma fala pode ter **`velocidade`** e **`tom`** próprios, que valem só para ela (veja a fala da cena 3).

No terminal aparece quanto tempo cada fala ocupou. Se uma fala não couber, aparece **"NÃO CABE"**. Nesse caso, encurte o texto, aumente a `velocidade` ou aumente o `fim`.

> Atenção: a vírgula no fim das linhas do JSON importa. Se o VS Code sublinhar algo em vermelho, falta ou sobra uma vírgula ou aspas.

## 2. Mudar as legendas da tela

As legendas ficam em `barbearia-reels.html`. Procure (**Ctrl+F**) por `class="cap"`; há uma por cena. Cada `<span class="a-up" …>` é uma linha que entra na tela, e `style="--t:14.3s"` é o segundo em que ela aparece. Trechos dentro de `<span class="hl">…</span>` ficam em rosa.

Para ver o resultado antes de gerar o vídeo:

- **Ctrl+Shift+P** › `Tasks: Run Task` › **Abrir prévia da animação no navegador**

Para gerar o vídeo:

- **Ctrl+Shift+P** › `Tasks: Run Task` › **Renderizar animação + narração**
- Leva uns 3 minutos e já refaz a narração no fim.

## Precisa estar instalado

Já está tudo instalado neste computador:

- Python com `edge-tts` (`pip install edge-tts`)
- Node.js (depois rode `npm install` nesta pasta)
- ffmpeg
- Google Chrome ou Microsoft Edge

A narração usa as vozes online da Microsoft, então precisa de internet.
