# 🎯 HASTUR — Sesión 2026-03-31

## Estado Actual
**Hora:** Pausa en BN-003
**Progreso:** 2/6 bloques completados (33%)
**Dev Server:** `npm run dev` desde `src/` en puerto 5160 (estándar del proyecto)

---

## ✅ Completado

### BN-001 — Setup React + Modelo de Datos
- ✅ Vite + React + TypeScript inicializado
- ✅ TailwindCSS v3 + shadcn/ui configurado
- ✅ Interfaces TypeScript en `src/types/index.ts`
- ✅ Store localStorage funcional en `src/store/index.ts`
- ✅ Agent configs en `src/config/agents.ts`

### BN-002 — Layout IDE Shell
- ✅ Activity bar (46px) con navegación
- ✅ Top bar con logo HASTUR + tabs
- ✅ 3 vistas: Orquestar, Trabajos, Docs
- ✅ Terminal colapsable con logs
- ✅ Tema dark glassmorphic (#07070b)
- ✅ TypeScript compilando sin errores

---

## ⬜ Próximo: BN-003

**Descripción:** Panel de visión + integración Claude API

**Tareas:**
1. Crear `views/Orquestar.tsx` con:
   - Textarea para escribir visión
   - Botón "Enviar a Rosario → Generar Bloques"
   - Selector de proyecto activo
   - Shortcut ⌘+Enter

2. Integrar Claude API:
   - System prompt de Arquitecto (está en `config/agents.ts`)
   - Recibir visión → Generar PRD + N bloques
   - Parsear respuesta → crear objetos Block
   - Guardar en store (`addBlock()`)

3. Generar archivos:
   - `vision.md` automáticamente
   - Actualizar `project.json` (blocks_count)
   - Agregar entrada en changelog

4. Validar:
   - [ ] Escribir visión → se generan bloques reales via API
   - [ ] Bloques aparecen en pipeline (BN-004)
   - [ ] Archivos se pueden exportar (BN-006)

---

## 🛠️ Stack Actual

```
src/
├── src/
│   ├── types/
│   │   ├── index.ts         (Project, Block, etc.)
│   │   └── ui.ts            (View type)
│   ├── store/
│   │   └── index.ts         (localStorage CRUD)
│   ├── config/
│   │   └── agents.ts        (system prompts)
│   ├── components/
│   │   └── layout/
│   │       ├── ActivityBar.tsx
│   │       ├── TopBar.tsx
│   │       └── Terminal.tsx
│   ├── views/
│   │   ├── Orquestar.tsx    (placeholder → reemplazar BN-003)
│   │   ├── Trabajos.tsx     (placeholder)
│   │   └── Docs.tsx         (placeholder)
│   ├── App.tsx              (layout completo)
│   ├── index.css            (dark theme)
│   └── main.tsx             (dark class agregado)
├── package.json
├── vite.config.ts           (puerto 5174)
└── tsconfig.json + app.json (paths alias @/*)
```

---

## 📋 Skills Instaladas

3 skills en `~\.agents\skills\`:
1. **doc-prd** — Genera PRDs automáticamente
2. **ai-automation-workflows** — Automatiza workflows con múltiples LLMs
3. **orchestration** — Asigna agentes óptimamente

→ Se usan en BN-003 para generar PRD + asignar agentes automáticamente

---

## 🚀 Cómo Continuar

1. **Arrancar servidor:**
   ```bash
   run.bat  # doble click
   ```
   O:
   ```bash
   cd src && npm run dev
   ```
   Abre automáticamente en `http://localhost:5160`

2. **Continuar con BN-003:**
   - Crear textarea en `views/Orquestar.tsx`
   - Integrar Claude API (usar `config/agents.ts` system prompt)
   - Generar bloques con skill `orchestration`
   - Conectar al store

3. **Comando para ver el proyecto:**
   ```bash
   cd toro-cockpit-project && run.bat
   ```

---

## 📊 Próximos Bloques

```
BN-003 ⬜ — Panel visión + Claude API      (Claude)
BN-004 ⬜ — Pipeline Kanban               (Gemini AG)
BN-005 ⬜ — Copiar Prompt + Pegar Output  (Claude)
BN-006 ⬜ — Bandeja + Docs + Export ZIP   (Gemini AG)
```

---

**Guardado:** 2026-03-31 11:30
**Método:** TORO Vibe Coding (usando el método que estamos construyendo)
