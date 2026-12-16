# Estudio de videos animados faceless: catálogo de estilos

Cada estilo tiene un número fijo. Cuando me mandes una voz o un guion, te propongo uno (o una mezcla por escena) con este número.
Las imágenes de referencia están en `studio/referencias/`.

| # | Estilo | Motor (repo) | Para qué sirve | Formato / ritmo | Coste aquí |
|---|--------|--------------|----------------|-----------------|------------|
| **01** | **Stickman 3D** (muñecos de cabeza de frijol y palitos en un mundo 3D pintado) | `claude-animated-shorts` (three.js + Remotion) | Historias reales con giro, "pasó algo absurdo", historia, ciencia | 9:16, 50–70 s, cortes + travellings suaves | Alto: ~3,7 s/fotograma (≈1,5 h por minuto a 540x960) |
| **02** | **Papel recortado** (formas de papel con textura, mascota caja con sombrero, carteles, sellos, subtítulos palabra a palabra) | `paper-reel` (canvas + Playwright) | Tips, datos, "3 cosas que…", llamadas a la acción | 9:16, 18–30 s, un corte por frase | Bajo (~30 s de render) |
| **03** | **Pizarra blanca** (rotulador negro trazo a trazo, estilo Excalidraw) | `explainer-studio` (whiteboard) | Explicar cómo funciona algo, comparar | 16:9 nativo (hay que adaptarlo a 9:16), 45–60 s | Bajo |
| **04** | **Pizarra con mano real** (mano que dibuja, sombreado, cuadrícula de papel) | `doudou-remotion-whiteboard-skill` (Remotion) | Procesos paso a paso, "te lo dibujo" | Libre | Bajo. **Licencia no comercial (CC BY-NC)**: para anuncios de un negocio hay que pedir permiso al autor o usar el 03 |
| **05** | **Plano / blueprint** (líneas blancas sobre azul, anotaciones a máquina) | `explainer-studio` (blueprint) | Cómo funciona una póliza, estructura, números | 16:9 → 9:16 | Bajo |
| **06** | **Tinta y acuarela** (tinta china / boceto sepia con acuarela) | `explainer-studio` (ink-wash, urban-sketch) | Mensajes emocionales, familia, reflexión | 16:9 → 9:16 | Bajo |
| **07** | **Títulos de espías años 60** (papel recortado en 4 colores, fondos que cambian) | `explainer-studio` (spy-titles) | Ganchos de misterio, "esto no te lo cuentan", comparativas | 16:9 → 9:16 | Bajo |
| **08** | **Sombras chinescas** (marionetas de cuero a contraluz) | `explainer-studio` (shadow-puppet) | Fábulas, orígenes, historias contadas | 16:9 → 9:16 | Bajo |
| **09** | **Tipografía suiza** (rejilla, bloques negros, un solo rojo) | `explainer-studio` (swiss-motion) | Una sola idea fuerte, cifras, frases de impacto | 16:9 → 9:16 | Bajo |
| **10** | **Terminal ASCII** (monitor ámbar, todo con caracteres) | `explainer-studio` (ascii-crt) | Tecnología, IA, automatización | 16:9 → 9:16 | Bajo |

## Cómo elijo el estilo (regla rápida)
1. **¿Hay una historia con personajes y un giro?** → 01 Stickman 3D (o 08 si es una fábula).
2. **¿Es un tip corto con llamada a la acción?** → 02 Papel recortado.
3. **¿Hay que explicar cómo funciona algo?** → 03 Pizarra o 05 Blueprint.
4. **¿Es emocional (familia, miedo, protección)?** → 06 Tinta y acuarela.
5. **¿Gancho de misterio o "verdad oculta"?** → 07 Espías.
6. **¿Una cifra o frase de impacto?** → 09 Tipografía suiza.

Se pueden mezclar por escena en un mismo video (por ejemplo, gancho en 01 y explicación en 05), siempre con la misma paleta y tipografía para que se sienta una sola marca.

## Lo que aprendí de cada repo (resumen)
- **claude-animated-shorts**: la voz manda; cada reacción visual cae 0–3 fotogramas antes de su palabra. Gancho absurdo en la primera línea, escalada en 3–4 golpes, "Por suerte / Por desgracia", una analogía cotidiana y un remate que vuelve al inicio. Cámara siempre en movimiento (nada quieto más de 4 fotogramas), cortes en los saltos grandes, sacudidas en los impactos, desenfoque de lente en primeros planos.
- **paper-reel**: una escena por frase, corte duro 0,1 s antes de cada frase. Cada escena: un mundo de fondo propio, un cartel con titular de 2–5 palabras, un objeto protagonista que actúa sobre una palabra, la mascota con un sombrero distinto, 3+ detalles de fondo y subtítulos palabra a palabra. Sonido a −14 LUFS con base lo-fi.
- **explainer-studio**: el storyboard dice *qué* y *cuándo*; el estilo dice *cómo se ve*. Un mismo storyboard se renderiza en 8 estilos para comparar. Cada cifra con su fuente.
- **doudou-remotion-whiteboard-skill**: trazos con micro-temblor, mano real que sigue la punta del lápiz, sombreado cruzado, papeles (boceto, blueprint, pizarra verde, kraft).
- **storyboard-ai**: pipeline "director + agentes" con Gemini (investigación, guion, imágenes de pizarra, voz, subtítulos). Idea útil: estirar animaciones estáticas al largo de la voz para ahorrar. Necesita clave de Gemini y es GPL.
- **blender-skills**: 28 skills de Blender; la más útil para nosotros es `blender-stylized-npr` (cel shading, contornos de tinta, Grease Pencil) para una futura versión 3D toon de más calidad. Necesita Blender instalado.
- **claudedesignskills**: piezas para construir (GSAP, Lottie, React Three Fiber, PixiJS, Rive, Spline). Sirven para efectos, transiciones y animaciones de texto sobre cualquier estilo.
- **awesome-astra-prompts**: biblioteca de 441 prompts de escenas 3D (Blender, Three.js). Sirve como banco de ideas de escenarios.
