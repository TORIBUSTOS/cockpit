# ARCHITECTURE — HASTUR

Diagrama técnico y explicación de la arquitectura.

## Frontend (React 18 + Vite)

- Views: Orquestar, Trabajos, Docs, Temas
- Components: BlockCard, FilterBar, Modals
- Design System: Reactivo con tokens CSS
- State: Context API + localStorage
- Port: 5160

## Backend (Express.js + Node.js)

- Health Check: GET /health
- Claude: generate-block, execute
- Rosario (OpenAI): generate-blocks, execute
- Gemini: explore, execute
- Universal: /api/agent/execute dispatcher
- Port: 3001

## External APIs

- Anthropic (Claude)
- OpenAI (ChatGPT)
- Google (Gemini)

## Data Flow

1. Usuario escribe visión en Orquestar
2. Presiona Cmd+Enter
3. Frontend fetch POST /api/claude/generate-block
4. Claude API genera bloques estructurados
5. Frontend parsea y guarda en store
6. Bloques aparecen en Trabajos (Kanban)

## Design System (Reactivo)

- ThemeContext (global)
- useDesignTokens hook (acceso reactivo)
- CSS variables inyectadas dinámicamente
- 8 componentes reactivos (Button, Input, etc.)
- 4 presets (Default, Dark, Cyberpunk, Ocean)

Última actualización: 2026-04-01
