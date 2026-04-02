# Cómo Funciona Este MVP — Guía Técnica para Mortales

> Todo lo que necesitás saber para entender qué hay adentro de esta cosa y cómo encajan las piezas.

---

## La Arquitectura en una Servilleta

```
┌─────────────────────────────────────────────────────────┐
│                    TU NAVEGADOR                          │
│                                                          │
│  ┌──────────┐ ┌──────────────────────────────────────┐  │
│  │ Activity  │ │           Vista Activa                │  │
│  │ Bar       │ │                                      │  │
│  │           │ │  Orquestar / Trabajos / Docs /       │  │
│  │ 📊 Orq   │ │  Temas / RAG                         │  │
│  │ 💼 Trab  │ │                                      │  │
│  │ 📄 Docs  │ │  Componentes reutilizables:          │  │
│  │ 🎨 Temas │ │  BlockCard, FilterBar, ModalBlockEdit│  │
│  │ 📖 RAG   │ │  PasteOutputModal, ContextSidebar    │  │
│  │           │ │  TokenGrid, ThemeControls             │  │
│  └──────────┘ └──────────────────────────────────────┘  │
│                                                          │
│  ┌──────────────────────────────────────────────────┐   │
│  │              TopBar (tabs + acciones)              │   │
│  └──────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────┐   │
│  │              Terminal (log del sistema)            │   │
│  └──────────────────────────────────────────────────┘   │
│                                                          │
│  ┌──────────────┐                                       │
│  │  Zustand      │ ← Estado global reactivo             │
│  │  + persist    │ ← Se guarda en localStorage          │
│  └──────┬───────┘                                       │
│         │                                                │
└─────────┼────────────────────────────────────────────────┘
          │
          │ fetch HTTP (solo para Claude API)
          ▼
┌──────────────────┐
│  Backend Express  │ ← localhost:3001
│  server.ts        │
│                    │
│  POST /api/claude/ │ ← Llama a Anthropic con la API key
│  generate-block    │    que está en .env (nunca sale al front)
│                    │
│  GET /health       │ ← Para verificar que el server anda
└──────────────────┘
```

---

## Las 5 Vistas — Qué Hace Cada Una

### 1. Orquestar (la principal)

Es donde arranca todo. Tiene tres zonas:

**Panel de Visión (izquierda, zona central)**
- Un textarea grande donde escribís la idea del proyecto
- Botón "Guardar Visión" → crea `vision.md` en el store y genera entrada en changelog
- Botón "Enviar a Rosario" → manda la visión al backend → Claude la procesa → devuelve bloques

**Preview de Bloques Generados**
- Después de que Rosario procesa, los bloques aparecen acá abajo
- Mostrás ID, título, estado y agente asignado
- Son los últimos 5 bloques generados

**Context Sidebar (derecha)**
- Estadísticas del proyecto: total, completados, fallidos, pendientes
- Barra de progreso
- Stack tecnológico del proyecto
- Agentes activos con conteo de bloques
- Últimas notas y decisiones del changelog

**Agentes Externos**
- Detecta herramientas tipo Roo-Cline, Continue, Windsurf
- Las muestra como cards con su LLM asociado

---

### 2. Trabajos (el kanban)

Es la cola de ejecución. Acá los bloques se mueven por estados.

**FilterBar (arriba)**
- Búsqueda por texto (título o ID del bloque)
- Filtro por agente (Rosario, Gemini, Claude, Tori + externos)
- Filtro por estado (pendiente, en-cola, ejecutando, revisión, completado, fallido)

**Grid de BlockCards**
- Cada bloque es una card arrastratable (drag & drop)
- Botones por bloque:
  - 📋 Copiar Prompt → genera prompt completo para el agente
  - 📥 Pegar Output → abre modal para pegar lo que devolvió el agente
  - ✏️ Editar → abre modal para cambiar título/instrucciones/agente
  - ▶ Ejecutar → dispara la ejecución via API
  - 📄 Duplicar → crea una copia del bloque
  - 🗑️ Eliminar → lo borra

**Estado rápido (chips en cada card)**
- 6 botones chicos: P (pendiente), E (en-cola), E (ejecutando), R (revisión), C (completado), F (fallido)
- Click para cambiar estado directo

**Indicador de output**
- Si el bloque ya tiene output pegado, aparece un badge verde con cantidad de caracteres

**Undo/Redo**
- Botones arriba a la derecha
- Historial de hasta 50 cambios
- Atajos: Ctrl+Z / Ctrl+Shift+Z

---

### 3. Docs (dashboard y exportación)

Acá ves el panorama general del proyecto.

**Stats Grid (5 métricas)**
- Total de bloques
- Completados (verde)
- Fallidos (rojo)
- En ejecución (amarillo)
- Pendientes (gris)

**Barra de Progreso**
- Porcentaje de bloques completados vs total
- Se pone verde cuando llega a 100%

**3 botones de exportación:**
- Exportar JSON → archivo con proyecto, bloques, changelog y stats
- Exportar Markdown → reporte legible con todo el detalle
- Exportar ZIP → estructura completa de carpetas:
  ```
  proyecto/
  ├── docs/PRD.md
  ├── docs/architecture.md
  ├── docs/decisions/DEC-XXX.md
  ├── cockpit/project.json
  ├── cockpit/vision.md
  ├── cockpit/blocks/BN-XXX.md
  ├── cockpit/outputs/BN-XXX-output.md
  ├── cockpit/log.jsonl
  └── README.md
  ```

**Changelog**
- Lista scrolleable con todas las entradas
- Cada entrada: timestamp, actor (badge con color), acción, detalle
- Las que tienen "noteForNext" muestran un ícono de nota

---

### 4. Temas (personalización visual)

Editor de design tokens.

**Presets (4):**
- Default, Dark, Cyberpunk, Ocean
- Click en uno y se aplica instantáneo

**TokenGrid**
- Grid editable de colores con preview visual
- Podés cambiar: primary, secondary, accent, background, surface, error, success, info, y los colores de cada agente

**Controles:**
- Exportar JSON del tema actual
- Importar JSON de un tema externo
- Resetear a default
- Undo/Redo de cambios de tema

---

### 5. RAG (base de conocimiento)

Documentación operativa accesible desde la UI.

**4 documentos:**
- Qué es HASTUR → explicación general
- Leyes TORO → 10 reglas de operación
- Manual de Vibe Coding → método completo con fases, agentes, prácticas
- Workflows → 8 recetas paso-a-paso

**Formato:**
- Sidebar izquierdo con selector de documentos
- Contenido en secciones expandibles/colapsables
- Cada sección se abre con un click

---

## El Estado — Cómo se Guardan las Cosas

Todo el estado vive en **Zustand** con middleware **persist**. Eso significa:

```
Zustand Store (en memoria)
    │
    │ automático, en cada cambio
    ▼
localStorage (clave: 'toro-cockpit-v1')
    │
    │ cuando cerrás y abrís el browser
    ▼
Zustand Store (rehidratado)
```

**Qué se guarda:**
- `projects[]` — Lista de proyectos con nombre, descripción, visión, stack
- `blocks[]` — Todos los bloques con instrucciones, output, estado, agente
- `changelog[]` — Historial de acciones (append-only)
- `docs[]` — Documentos generados (PRDs, arquitecturas, etc.)
- `externalAgents[]` — Agentes externos detectados
- `activeProjectId` — Qué proyecto está seleccionado

**Funciones del store:**
- CRUD completo para proyectos, bloques, docs
- `addChangelog()` → agrega entrada al historial
- `updateBlockStatus()` → cambia estado + actualiza timestamp
- Todas las funciones se exportan para uso directo o via hook `useStore()`

---

## El Backend — Mínimo pero Necesario

El backend existe por una sola razón: **la API key de Anthropic no puede estar en el frontend**. Si la pusieras en el código del browser, cualquiera la vería en el inspector.

```
server.ts (raíz del proyecto)
├── Express en puerto 3001
├── CORS habilitado para el frontend
├── dotenv carga .env con ANTHROPIC_API_KEY
│
├── POST /api/claude/generate-block
│   ├── Recibe: { vision: string }
│   ├── Llama a Anthropic SDK (claude-3-5-sonnet)
│   ├── Parsea la respuesta JSON
│   └── Devuelve: { success: true, data: Block }
│
└── GET /health
    └── Devuelve: { status: 'ok', apiKey: true/false }
```

**Para arrancar todo:**
```bash
npm run dev:all
# Levanta frontend (puerto 5160) + backend (puerto 3001) en paralelo
```

---

## Los Componentes — Piezas Reutilizables

### Componentes de Negocio (src/components/)

| Componente | Qué hace | Dónde se usa |
|------------|----------|--------------|
| **BlockCard** | Card individual de bloque con todas las acciones | Trabajos |
| **FilterBar** | Barra de búsqueda + filtros por agente/estado | Trabajos |
| **ModalBlockEdit** | Modal para editar título, instrucciones, agente | Trabajos |
| **PasteOutputModal** | Modal para pegar output del agente + seleccionar resultado | Trabajos |
| **ContextSidebar** | Panel lateral con stats, stack, agentes, decisiones | Orquestar |
| **TokenGrid** | Grid de colores editables del tema | Temas |
| **ThemeControls** | Botones exportar/importar/resetear tema | Temas |

### Componentes de Layout (src/components/layout/)

| Componente | Qué hace |
|------------|----------|
| **ActivityBar** | Barra vertical izquierda con íconos de navegación (5 vistas) |
| **TopBar** | Barra superior con tabs, acciones rápidas (save/undo/redo) y status de agentes |
| **Terminal** | Panel inferior colapsable con log del sistema |

### Design System (src/design/components/)

13 componentes base: Button, Badge, Dialog, Alert, Input, SearchInput, Select, Toast, Tooltip, ProgressBar, Spinner, NumberInput, Breadcrumb.

Todos usan `useDesignTokens()` para colores, spacing, tipografía y sombras del tema activo.

---

## Los Hooks — Lógica Reutilizable

| Hook | Qué hace |
|------|----------|
| **useClaudeAPI** | Llama al backend para generar bloques con Claude |
| **useExecutor** | Ejecuta un bloque via API y actualiza su estado |
| **useHistory** | Undo/redo genérico con límite de 50 cambios |
| **useKeyboardShortcuts** | Atajos: Ctrl+S, Ctrl+Z, Ctrl+Shift+Z, Ctrl+D, etc. |
| **useTheme** | Gestión de temas: presets, tokens, persistencia |
| **useDesignTokens** | Retorna los tokens activos del tema para inline styles |
| **useToast** | Sistema de notificaciones toast (success, error, warning, info) |

---

## El Flujo de Datos — De Punta a Punta

### Cuando escribís una visión y generás bloques:

```
1. Escribís en el textarea de Orquestar
2. Click "Guardar Visión"
   → store.saveProject({ ...project, vision })
   → store.saveDoc(vision.md)
   → store.addChangelog({ actor: 'tori', action: 'vision-guardada' })

3. Click "Enviar a Rosario"
   → useClaudeAPI.generateBlock(vision)
   → fetch POST localhost:3001/api/claude/generate-block
   → Backend llama a Anthropic SDK
   → Respuesta parseada como JSON
   → store.addBlock(newBlock)
   → store.addChangelog({ actor: 'rosario', action: 'bloques-generados' })

4. El bloque aparece en la vista Trabajos
```

### Cuando ejecutás un bloque:

```
1. En Trabajos, click "Copiar Prompt" en un bloque
   → Se arma: system prompt + instrucciones + changelog + template output
   → Se copia al clipboard

2. Pegás en la ventana del agente (ChatGPT/Gemini/Claude)
   → El agente trabaja y devuelve output

3. Click "Pegar Output" en el bloque
   → Pegás el texto en el modal
   → Elegís: Revisión / Completado / Fallido
   → store.updateBlock(id, { output, status })
   → store.addChangelog({ actor: 'tori', action: 'output-registrado' })

4. El bloque cambia de color/estado en la UI
```

### Cuando exportás:

```
1. En Docs, click "Exportar ZIP"
   → JSZip crea estructura de carpetas
   → Mete: project.json, vision.md, bloques, outputs, log.jsonl, README.md
   → Genera blob → descarga automática
```

---

## Stack Tecnológico

| Capa | Tecnología | Para qué |
|------|------------|----------|
| Framework | React 18 + TypeScript | UI reactiva con tipos |
| Estado | Zustand + persist | Estado global sin boilerplate |
| Estilos | Tailwind + inline tokens | Theming dinámico |
| Iconos | Lucide React | Iconos SVG consistentes |
| Tipografía | JetBrains Mono + Space Grotesk | Código + UI |
| Backend | Express + Anthropic SDK | Proxy seguro a Claude API |
| Build | Vite 8 | Build rápido, HMR instantáneo |
| Export | JSZip | Generación de ZIP en el browser |

---

## Cómo Arrancar el Proyecto

```bash
# 1. Instalar dependencias
cd src
npm install

# 2. Configurar API key
# Crear archivo .env en la raíz con:
# ANTHROPIC_API_KEY=sk-ant-api03-tu-clave-aca

# 3. Arrancar todo junto
npm run dev:all
# Frontend → http://localhost:5160
# Backend  → http://localhost:3001

# O por separado:
npm run dev      # solo frontend
npm run server   # solo backend
```

---

## Lo Que NO Hace Este MVP

Para que quede claro dónde terminan los límites:

- **No ejecuta código** — Solo genera archivos y prompts
- **No conecta agentes entre sí** — El Director es el intermediario manual
- **No tiene autenticación** — Es local, un solo usuario
- **No es responsive** — Diseñado para desktop/laptop
- **No tiene GitHub integration** — Export manual via ZIP
- **No tiene base de datos** — Todo en localStorage del browser
- **No hace deploy automático** — Es una herramienta local de orquestación

---

*Este documento describe el MVP tal cual está implementado. Cada feature mencionada acá funciona y está conectada. Si algo no anda, revisá el changelog o los docs de troubleshooting.*
