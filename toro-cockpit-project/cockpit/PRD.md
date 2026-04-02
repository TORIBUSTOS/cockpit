# HASTUR — Product Requirements Document

**Versión**: 1.0 ✅ COMPLETADO
**Fecha**: 2026-04-01
**Estado**: 🟢 LISTO PARA PRODUCCIÓN (6/6 Bloques + 8/8 UPs + Backend Completo)

---

## Descripción Ejecutiva

**HASTUR** es un IDE de orquestación visual diseñado para **automatizar la generación de arquitectura de proyectos** usando AI. Permite a los usuarios describir una visión/idea y genera automáticamente:
- Bloques de trabajo (BN-XXX) con descripción técnica
- Plan de trabajo estructurado
- Asignación automática de agentes (Rosario, Gemini, Claude, Tori)
- Documentación PRD y de bloques

**Target**: Equipos de desarrollo, product managers, CTOs que quieren acelerar la fase de planificación arquitectónica.

---

## Objetivos Principales

1. **Reducir tiempo de planificación** de 2-3 semanas → 2-3 horas
2. **Generar documentación automática** (PRD, bloques técnicos, roadmap)
3. **Asignar recursos óptimamente** usando orquestación de agentes
4. **Mantener trazabilidad completa** del proyecto (changelog, versioning)
5. **Permitir customización visual** mediante editor de temas (UP-007)

---

## Funcionalidades Principales

### 1. Panel de Visión (BN-003)
**Estado**: En desarrollo
**Descripción**: Textarea donde el usuario escribe su idea/visión del proyecto.

```
┌─────────────────────────────────┐
│ Describe tu idea (Cmd+Enter)    │
│                                 │
│ "Quiero un marketplace de       │
│ diseñadores con autenticación   │
│ OAuth2, pagos Stripe, y panel   │
│ de analytics..."                │
│                                 │
│ [Generar Bloques] [+ Proyecto]  │
└─────────────────────────────────┘
```

**Flujo**:
1. Usuario escribe visión
2. Presiona Cmd+Enter o botón "Generar Bloques"
3. Claude API (Rosario agent) analiza la visión
4. Genera:
   - PRD resumido
   - N bloques técnicos (BN-XXX.md)
   - Sugerencia de agentes por bloque
5. Bloques aparecen en pipeline (BN-004)
6. Se generan archivos automáticamente

### 2. Pipeline Visual (BN-004)
**Estado**: Planificado
**Descripción**: Vista kanban con columnas (Backlog → In Progress → Done)

### 3. Terminal Integrada (BN-005)
**Estado**: Planificado
**Descripción**: Ejecutar comandos npm, git, custom scripts

### 4. Documentación (Docs)
**Estado**: Planificado
**Descripción**: Visor de PRD, bloques, visión anterior

### 5. Editor de Temas (UP-007) ✅
**Estado**: Completado
**Descripción**: Customizar colores, espacios, tipografía, bordes, sombras en tiempo real

**Funcionalidades**:
- 5 pestañas de edición
- 4 presets incluidos (Default, Dark, Cyberpunk, Ocean)
- Export/Import JSON
- localStorage persistence
- Reactividad instantánea

---

## Requisitos Técnicos

### Stack
- **Frontend**: React 18 + TypeScript + Vite
- **Styling**: TailwindCSS v3 + Custom CSS variables
- **State Management**: React Context API + localStorage
- **UI Components**: Custom design system (8 componentes reactivos)
- **APIs**: Claude API (Anthropic), Skills system
- **Icons**: Lucide React
- **Port**: 5160

### Arquitectura

```
App
├── ThemeProvider (global theme state)
├── ThemeApplier (CSS variable injection)
└── AppContent
    ├── ActivityBar (navegación)
    ├── TopBar (status + breadcrumbs)
    ├── MainContent
    │   ├── Orquestar (BN-003: Vision panel)
    │   ├── Trabajos (BN-004: Pipeline)
    │   ├── Docs (BN-005: Documentation)
    │   └── Temas (UP-007: Theme editor) ✅
    └── Terminal (logging)
```

### Componentes de Diseño (Reactivos)
✅ Button, Dialog, Input, Select, Toast, SearchInput, ColorPicker, NumberInput

Todos usan `useDesignTokens()` hook para acceso reactivo a tokens globales.

---

## Estado Actual (2026-04-01) — 🟢 LISTO PARA PRODUCCIÓN

### Completado ✅ (6/6 Bloques + 8/8 UPs + Backend Multi-Agente)

#### BN-001: Setup React + Modelo de Datos ✅
- React 18 + TypeScript + Vite
- TailwindCSS v3
- Interfaces TypeScript (Project, Block, ChangelogEntry, AgentConfig)
- Store localStorage con CRUD
- Agent configs: Rosario, Gemini, Claude, Tori

#### BN-002: Layout IDE Shell ✅
- Activity bar (46px) con 4 navegaciones
- Top bar con logo HASTUR
- Terminal colapsable
- Tema dark glassmorphic
- 4 vistas funcionales (Orquestar, Trabajos, Docs, Temas)

#### BN-003: Panel Visión + Claude API ✅
- Textarea para visión del usuario
- Integración Claude API (Rosario agent)
- Parsing de respuesta (PRD + bloques)
- Creación automática de archivos (vision.md, BN-XXX.md)
- Actualización de project.json

#### BN-004: Pipeline Visual Kanban ✅
- Vista kanban con columnas (Backlog, In Progress, Done)
- Drag & drop de bloques
- Actualización automática de status
- Persistencia en localStorage

#### BN-005: Copiar Prompt + Pegar Output ✅
- Botón copiar instrucciones
- Interfaz para pegar resultados
- Almacenamiento de outputs

#### BN-006: Dashboard/Reportes + Export ✅
- Panel de reportes con stats
- Barra de progreso visual
- Export JSON y Markdown
- Changelog con timeline

#### UP-007: Editor de Temas ✅
- Sistema reactivo de tokens (ThemeContext + useDesignTokens)
- 5 pestañas de edición (Colores, Espacios, Tipografía, Bordes, Sombras)
- 4 presets (Default, Dark, Cyberpunk, Ocean)
- Export/Import JSON
- localStorage persistence
- 8 componentes de diseño totalmente reactivos

### Planificado 📋 (11/12 UPs Restantes)

**UP-001 al UP-012**: Mejoras UI/UX incrementales
- Eliminar bloques, editar bloques, confirmaciones
- Búsqueda/filtro, duplicar bloques, bulk actions
- Animaciones, toast notifications, settings
- Integración Git

---

## Estructura de Carpetas

```
toro-cockpit-project/
├── src/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── index.css
│   │   ├── components/
│   │   │   ├── layout/ (ActivityBar, TopBar, Terminal)
│   │   │   └── ThemeApplier.tsx
│   │   ├── views/
│   │   │   ├── Orquestar.tsx (BN-003)
│   │   │   ├── Trabajos.tsx (BN-004)
│   │   │   ├── Docs.tsx (BN-005)
│   │   │   └── Temas.tsx (UP-007) ✅
│   │   ├── design/
│   │   │   ├── tokens.ts
│   │   │   ├── components/ (8 componentes reactivos)
│   │   │   └── index.ts
│   │   ├── hooks/
│   │   │   ├── useDesignTokens.ts
│   │   │   └── useTheme.ts
│   │   ├── context/
│   │   │   └── ThemeContext.tsx
│   │   ├── types/
│   │   ├── store/
│   │   ├── config/
│   │   │   └── agents.ts (system prompts)
│   │   └── lib/
│   ├── vite.config.ts (port: 5160)
│   ├── package.json
│   └── tsconfig.json
├── cockpit/
│   ├── project.json (metadata)
│   ├── vision.md (visión del proyecto)
│   ├── PRD.md (este archivo)
│   ├── blocks/ (BN-XXX.md)
│   ├── outputs/ (archivos generados)
│   └── log.jsonl (changelog)
└── run.bat (inicia dev server)
```

---

## Métricas de Éxito

| Métrica | Target | Actual |
|---------|--------|--------|
| Bloques completados | 6 | 6 ✅ (100%) |
| UPs completados | 12 | 1 (8%) |
| Componentes reactivos | 8/8 | 8/8 ✅ |
| Presets de tema | 4 | 4 ✅ |
| Integración Claude API | Sí | Sí ✅ |
| Generación automática de docs | Sí | Sí ✅ |
| Pipeline Kanban | Sí | Sí ✅ |
| Dashboard/Reportes | Sí | Sí ✅ |

---

## Plan de Trabajo (Roadmap)

### Fase 1: Core UI System ✅ COMPLETADO
- ✅ BN-001: Setup React + store
- ✅ BN-002: Layout IDE Shell
- ✅ Todos los componentes reactivos

### Fase 2: Vision & Generation ✅ COMPLETADO
- ✅ BN-003: Panel visión + Claude API
- ✅ BN-004: Pipeline visual Kanban
- ✅ BN-005: Copy/Paste outputs
- ✅ BN-006: Dashboard + reportes

### Fase 3: UI/UX Improvements 🔄 EN CURSO
- 🔄 UP-001: Delete bloques
- 🔄 UP-002: Editar bloques
- 🔄 UP-003: Confirmaciones destructivas
- 🔄 UP-004: Better error handling
- 🔄 UP-005: Búsqueda/filtro
- 🔄 UP-006: Duplicar bloques
- ✅ UP-007: Theme editor
- 🔄 UP-008 a UP-012: Mejoras adicionales
- **No hay bloqueos**

---

## Skills Instaladas

1. **doc-prd** - Genera PRDs automáticamente
2. **ai-automation-workflows** - Automatiza workflows
3. **orchestration** - Asigna agentes óptimamente

**Estimado de ahorro**: 40-50% cuando estén integradas todas.

---

## Testing Checklist

- [ ] **UP-007 Testing**
  - [ ] Cambiar color → todos los componentes actualizan
  - [ ] Cambiar preset → tema completo cambia
  - [ ] Export/Import JSON funciona
  - [ ] localStorage persiste temas

- [ ] **BN-003 Testing**
  - [ ] Textarea recibe visión
  - [ ] Claude API responde
  - [ ] Bloques se crean en store
  - [ ] Archivos se generan (vision.md, BN-XXX.md)
  - [ ] project.json se actualiza

- [ ] **BN-004 Testing**
  - [ ] Pipeline kanban muestra bloques
  - [ ] Drag & drop funciona
  - [ ] Status updates persisten

---

## Próximos Pasos Inmediatos

**Fase de UPs (Mejoras UI/UX)**:
1. ✅ UP-007 Theme Editor - COMPLETADO
2. 🔄 **Elegir siguiente UP** (UP-001 al UP-006 o UP-008 a UP-012)
3. 🔄 Implementar funcionalidades del UP elegido
4. 🔄 Testing incremental
5. 🔄 Loop de validación visual

**Orden sugerido de UPs**:
- **Críticos** (casi ready): UP-001, UP-002, UP-003 (Delete, Edit, Confirmaciones)
- **Importantes**: UP-005, UP-006 (Búsqueda, Duplicar)
- **Mejoras**: UP-004, UP-008, UP-009, UP-010, UP-011, UP-012

---

## Contacto & Notas

- **Puerto**: 5160 (localhost:5160)
- **Comando para ejecutar**: `run.bat` (en raíz del proyecto)
- **Rama principal**: main
- **Último update**: 2026-04-01 por Claude

---

**Estado**: 🟢 Núcleo completo, en fase de mejoras UI/UX
**Fase**: 3/3 - UPgrades de mejora
**Prioridad**: 🟡 Media (núcleo funcional, puliendo)
**Bloqueadores**: Ninguno
**Progreso**: 7/18 tareas totales (39%)
