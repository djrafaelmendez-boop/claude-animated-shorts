# Estudio de videos animados faceless

- `ESTILOS.md`: catálogo de estilos numerados (01 Stickman 3D … 10 Terminal ASCII) y cómo elegir.
- `WORKFLOW.md`: de tu voz o guion al video final, paso a paso.
- `referencias/`: una imagen de referencia por estilo.
- `motor/`: scripts del render del estilo 01 (Remotion + three.js) y del montaje con voz y música.
- `proyectos/<nombre>/`: guion, voz, plan de planos y salida de cada video.

## Montar el motor del estilo 01 en un equipo nuevo
```bash
mkdir proj && cd proj && npm init -y
npm i remotion @remotion/cli @remotion/bundler @remotion/renderer @remotion/three react react-dom three @react-three/fiber @react-three/postprocessing postprocessing typescript
mkdir -p src/videos/bridge public && cp ../templates/bridge/* src/videos/bridge/ && cp ../studio/motor/index.ts src/
cp ../studio/motor/*.mjs ../studio/motor/assemble.py .
```
