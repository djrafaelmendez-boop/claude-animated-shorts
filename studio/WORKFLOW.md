# Workflow del estudio: de la voz al video

La idea: tú me das una voz (o un guion) y en pocos pasos sale el video.

## 1. Entrada
Cualquiera de estas dos:
- **Tu voz**: un audio (.wav o .mp3). Mejor si dejas una pausa corta entre frases.
- **Un guion**: yo genero la voz en Higgsfield (por defecto voz **Jake**, español, `speech_rate` +20, una toma por frase).

Todo va en `studio/proyectos/<nombre>/`:
```
GUION.md        frases numeradas + plano o escena de cada una
voz/            una toma por frase (01.wav, 02.wav, ...) o tu audio completo
plan.json       qué fotogramas o escena usa cada frase (lo genero yo)
salida/         video final, fotos de control y clips de prueba
```

## 2. Elegir estilo
Miro el guion y te propongo un estilo de `ESTILOS.md` (o uno por escena). Tú confirmas o cambias.

## 3. Tiempos
- Si la voz viene por frases, la duración de cada archivo marca cada escena (es exacto).
- Si es un audio completo, lo corto por silencios (ffmpeg `silencedetect`) para sacar dónde empieza cada frase.
- Regla de todos los repos: **la voz es el reloj**. Cada corte cae justo antes de su frase y cada acción visual 0–3 fotogramas antes de su palabra.

## 4. Pruebas antes del render final
1. Fotos fijas de 3–4 momentos clave.
2. Clips de prueba de 3 s.
3. Tú apruebas y lanzo el render completo.

## 5. Render, mezcla y entrega
- Render del video (en este contenedor, estilo 01 tarda ≈1,5 h por minuto a 540x960; los estilos 02–10 tardan minutos).
- Mezcla: voz sin tocar, música +3 dB respecto a la base, efectos −6 dB, total ≈ −14 LUFS.
- Control: sin fotogramas negros, congelados ni saltos; el video dura lo mismo que la voz.
- Te mando el MP4 y lo subo a la rama del repo.

## Comandos (estilo 01, proyecto de prueba en /home/user/proj)
```bash
node render.mjs out/tramo.mp4 <desde>-<hasta> 0.5    # renderiza un tramo de fotogramas
node still.mjs out/foto_ <f1,f2,...> 0.5              # fotos fijas
```

## Notas del render del estilo 01 (aprendidas en la prueba)
- Renderizar con `inputProps: { post: { dpr: 1 } }` (ya está en `motor/render_plan.mjs`). A escala 0.5 sin eso, algunos fotogramas salían con la imagen encogida en la esquina superior izquierda.
- Después de cada render: `python3 motor/qa.py <video.mp4>` lista los fotogramas con glitches (debe salir `glitches: []`).
- Renderizar en local con tarjeta gráfica: en la nube (sin GPU) va a ~4 s por fotograma.
