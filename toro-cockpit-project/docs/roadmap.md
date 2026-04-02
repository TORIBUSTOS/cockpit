# Roadmap — HASTUR

## Fase 1 — Artifact Funcional
**Objetivo:** Cockpit que cierra el flujo completo visión → bloques → outputs dentro de Claude.ai

### Entregables
- [ ] UI con 3 vistas (Orquestar, Trabajos, Docs)
- [ ] Panel de visión funcional que guarda en storage
- [ ] Generación de bloques negros vía Claude API (Rosario-mode)
- [ ] Pipeline de bloques con estados reales
- [ ] Botón "Copiar prompt" por bloque
- [ ] Input para pegar outputs de vuelta
- [ ] Persistencia con window.storage
- [ ] Exportar ZIP con estructura de carpetas

### Criterio de avance
Cuándo pasamos a Fase 2: Tori completa un proyecto real de punta a punta usando solo el Cockpit.

---

## Fase 2 — Multi-API + Web App
**Objetivo:** Integrar las 3 APIs reales (OpenAI, Gemini, Anthropic) en una web app standalone

### Entregables
- [ ] FastAPI backend con endpoints por agente
- [ ] API keys guardadas de forma segura (server-side)
- [ ] Envío directo a cada agente desde el Cockpit (sin copiar/pegar)
- [ ] Responses streameadas en tiempo real
- [ ] Deploy en Vercel o VPS

### Criterio de avance
Los 3 agentes responden desde el Cockpit sin abrir otra ventana.

---

## Fase 3 — Repo Integration
**Objetivo:** Sincronización directa con el filesystem local y GitHub

### Entregables
- [ ] GitHub API: crear repo, push archivos, leer estado
- [ ] File watcher local (via Electron o Claude Code)
- [ ] Importar outputs desde carpeta local
- [ ] Versionado de bloques y outputs en Git

---

## Backlog (ideas para después)
- Canvas visual tipo drag-and-drop para diseñar flujos de bloques
- Templates de proyecto pre-armados (dashboard, landing, API, etc.)
- Métricas de ejecución (tiempo por bloque, tasa de éxito por agente)
- Modo colaborativo (múltiples orquestadores)
- Integración con Notion MCP para sincronizar docs
- Marketplace de bloques reutilizables

---
*Generado por: Claude (Rosario-mode) | Fecha: 31/03/2026*
