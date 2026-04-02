# Arquitectura — HASTUR

## Visión general

SPA (Single Page Application) en React que se comunica con Claude API para generación de contenido. Persistencia vía window.storage (artifact) o localStorage (web app). Exportación de archivos como ZIP. Sin backend propio en el MVP.

## Diagrama de componentes

```
┌─────────────────────────────────────────────────┐
│                  HASTUR UI                 │
│                                                  │
│  ┌──────────┐  ┌──────────────┐  ┌───────────┐  │
│  │  Vision   │  │   Pipeline   │  │  Context   │  │
│  │  Panel    │  │   (Bloques)  │  │  Sidebar   │  │
│  │          │  │              │  │           │  │
│  │ textarea │  │ BN-001 [✓]  │  │ Stats     │  │
│  │ +enviar  │  │ BN-002 [⟳]  │  │ Stack     │  │
│  │          │  │ BN-003 [ ]  │  │ Agents    │  │
│  │ proyecto │  │              │  │ Decisions │  │
│  │ selector │  │ +copiar      │  │           │  │
│  │          │  │ +pegar output│  │           │  │
│  └──────────┘  └──────────────┘  └───────────┘  │
│                                                  │
│  ┌──────────────────────────────────────────────┐│
│  │              Terminal / Log                    ││
│  └──────────────────────────────────────────────┘│
│                                                  │
│  [Jobs Tab]  [Docs Tab]  [Export ZIP]            │
└───────────────┬─────────────────────────────────┘
                │
                ▼
    ┌───────────────────┐
    │   Claude API      │ ← Genera PRD, bloques, docs
    │   (Anthropic)     │    con system prompts por rol
    └───────────────────┘
                │
                ▼
    ┌───────────────────┐
    │  window.storage   │ ← Persistencia entre sesiones
    │  (o localStorage) │
    └───────────────────┘
                │
                ▼
    ┌───────────────────┐
    │   JSZip export    │ ← Genera ZIP descargable
    │   → repo local    │    con estructura docs/cockpit/src/
    └───────────────────┘
```

## Frontend

### Stack
- React 18 (functional components + hooks)
- TailwindCSS (inline styles en artifact, utility classes en web app)
- JetBrains Mono + Space Grotesk (tipografía)
- Lucide React (iconos)

### Estructura de componentes
```
App
├── TopBar (navegación, agent status)
├── ActivityBar (sidebar de íconos tipo VS Code)
├── OrchestrateView
│   ├── VisionPanel (textarea + enviar + project selector)
│   ├── PipelinePanel (lista de bloques + estados)
│   │   ├── BlockCard (bloque individual expandible)
│   │   ├── CopyPromptButton
│   │   └── PasteOutputModal
│   └── ContextSidebar (stats, stack, agents, decisions)
├── JobsView (grid de proyectos)
│   └── ProjectCard
├── DocsView (lista de documentos por proyecto)
├── Terminal (log de ejecución)
└── SettingsModal (API keys)
```

### Estado (State Management)
- useState/useReducer para estado local
- window.storage para persistencia
- No se necesita estado global complejo (no Redux)

## Claude API Integration

### Roles por system prompt

**Rosario-mode:** Genera PRD y bloques negros desde una visión
```
System: "Sos Rosario, el Arquitecto de TORO LAB. Tu trabajo es tomar
una visión en lenguaje natural y traducirla en: 1) Un PRD estructurado,
2) Bloques negros paso-a-paso para que otros agentes los ejecuten.
Respondé SOLO en JSON con el formato especificado."
```

**Claude-mode:** Ejecuta bloques técnicos y genera outputs estructurados
```
System: "Sos Claude, el Motor de Ejecución de TORO LAB. Recibís un
bloque negro con instrucciones paso-a-paso. Tu trabajo es ejecutar
y reportar en output estructurado."
```

### Modelo: claude-sonnet-4-20250514
### Max tokens: 4096 para PRD/bloques, 2048 para outputs

## Persistencia

### Estructura de datos en storage
```json
{
  "projects": [
    {
      "id": "PRJ-001",
      "name": "...",
      "vision": "...",
      "prd": "...",
      "architecture": "...",
      "roadmap": "...",
      "blocks": [...],
      "decisions": [...],
      "log": [...]
    }
  ],
  "settings": {
    "openai_key": "...",
    "gemini_key": "...",
    "anthropic_key": "..."
  }
}
```

## Exportación

JSZip genera un ZIP con esta estructura:
```
proyecto/
├── docs/PRD.md
├── docs/architecture.md
├── docs/roadmap.md
├── docs/decisions/DEC-XXX.md
├── cockpit/project.json
├── cockpit/vision.md
├── cockpit/blocks/BN-XXX.md
├── cockpit/outputs/BN-XXX-output.md
├── cockpit/log.jsonl
└── README.md
```

---
*Generado por: Claude (Rosario-mode) | Fecha: 31/03/2026*
