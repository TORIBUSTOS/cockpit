# HASTUR — HASTUR

## Estructura
- `src/` contiene package.json, vite.config, tsconfig — es el directorio de build
- `src/src/` contiene el codigo React (views, components, hooks, design, store)
- `docs/rag/` contiene los .md importados como ?raw por BaseConocimiento
- Build: `cd src && npm run build` | Dev: `cd src && npm run dev`

## Stack
- React 19 + TypeScript + Vite 8 + Tailwind CSS 3 + Zustand
- Design tokens en `src/src/design/tokens.ts` + `src/src/hooks/useTheme.ts`
- Backend multi-agente en `src/server.ts` (puerto 3001)
- Frontend en puerto 5160

## Estetica Visual
- Bloodborne / Gothic Dark + Gold — NO purple, NO glassmorphism brillante
- Paleta: backgrounds #040605/#0c1214/#141e22, gold #948161/#c8b162/#efc16a
- Headings: Inria Serif | Body: Inter | Code: JetBrains Mono
- Status colors desaturados, bordes sutiles con gold rgba
- Presets de tema: default (bloodborne gold), abyss, cathedral, hunter

## Gotchas
- `preview_start` falla en este entorno Windows — usar `npm run dev` via Bash
- Al cambiar paleta de colores, limpiar localStorage: `localStorage.removeItem('toro-cockpit-theme')`
- TypeScript strict: unused imports = build failure (TS6133), siempre limpiar
- Tema se persiste en localStorage key `toro-cockpit-theme` — override tema default
- Puerto 5160 puede quedar ocupado — Vite auto-incrementa a 5161

## Idioma
- Responder en espanol
- Codigo: comentarios en espanol, nombres de variables/types en ingles
