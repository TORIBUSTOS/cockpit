# PRD — HASTUR v1.0

## Resumen ejecutivo

HASTUR es un IDE de orquestación web que centraliza el flujo de trabajo del método TORO Vibe Coding. Permite al Director (Tori) gestionar proyectos completos desde una sola interfaz: definir la visión, generar bloques negros, asignar agentes, trackear ejecución, recopilar outputs estructurados y mantener un changelog vivo. Los agentes (Rosario/ChatGPT, Gemini AG, Claude) no se comunican entre sí — el repositorio de archivos es el bus de datos y el Cockpit es la UI que lo orquesta.

## Problema que resuelve

Hoy el flujo de vibe coding requiere saltar entre 3-4 ventanas (ChatGPT, Gemini, Claude, file manager), copiar/pegar contexto manualmente, y no hay trazabilidad centralizada de qué bloque ejecutó quién, qué output generó, ni dónde quedó el proyecto. Se pierde contexto entre sesiones y entre agentes.

## Usuarios objetivo

- **Primario:** Tori (Director/Orquestador) — único usuario del MVP
- **Secundario:** Cualquier orquestador que siga el método TORO Vibe Coding
- **Consumidores indirectos:** Los agentes IA que leen los archivos generados

## Modelo de operación

Los agentes NO se comunican entre sí. Cada uno:
1. Recibe un archivo de input (bloque negro + contexto)
2. Ejecuta
3. Genera un output estructurado (.md)
4. El output se descarga a la carpeta del proyecto
5. El Cockpit refleja el estado actualizado

El repo/carpeta local es la fuente de verdad. El Cockpit es la UI que lo visualiza y genera archivos.

## Features principales

### F1: Panel de Visión (Director Input)
**Descripción:** Textarea donde Tori escribe la visión en lenguaje natural. Al enviar, genera `vision.md`.
**Prioridad:** Alta
**Criterio de aceptación:** Texto → enviar → archivo generado → visible en panel.

### F2: Generador de Bloques Negros
**Descripción:** Claude API (Rosario-mode) toma la visión y genera PRD + bloques negros como archivos `.md` individuales.
**Prioridad:** Alta
**Criterio de aceptación:** Visión → N bloques con formato estándar (título, agente, pasos, validación).

### F3: Pipeline Kanban de Bloques
**Descripción:** Vista kanban con cards por bloque: ID, título, agente, status (pendiente → en cola → ejecutando → revisión → completado → fallido). Cambio de status genera entrada en changelog.
**Prioridad:** Alta
**Criterio de aceptación:** Bloques en columnas por status, movibles, changelog automático.

### F4: Botón "Copiar Prompt" por Agente
**Descripción:** Genera prompt completo para pegar en el agente: system prompt del rol + contexto + bloque + changelog.
**Prioridad:** Alta
**Criterio de aceptación:** Click → clipboard con prompt listo.

### F5: Input de Output Estructurado
**Descripción:** Campo para pegar output del agente → genera `BN-XXX-output.md` → actualiza changelog.
**Prioridad:** Alta
**Criterio de aceptación:** Pegar → parsear → guardar → bloque cambia status → changelog actualizado.

### F6: Changelog Vivo
**Descripción:** Log append-only con timestamp, actor, acción, contexto. Cualquier agente que lo lea sabe dónde quedó el proyecto.
**Prioridad:** Alta
**Criterio de aceptación:** Cada acción genera entrada. Exportable como `.md`.

### F7: Bandeja de Trabajos
**Descripción:** Vista de todos los proyectos con progreso, bloques, agentes. Click abre pipeline.
**Prioridad:** Media

### F8: Panel de Documentos
**Descripción:** Todos los docs generados: PRDs, arquitecturas, roadmaps, decisiones.
**Prioridad:** Media

### F9: Export ZIP
**Descripción:** Exporta proyecto completo como ZIP con estructura `docs/`, `cockpit/`, `src/`.
**Prioridad:** Alta

### F10: Persistencia
**Descripción:** Todo persiste entre sesiones (window.storage o localStorage).
**Prioridad:** Alta

## Stack técnico

| Capa | Tecnología | Justificación |
|------|-----------|---------------|
| Frontend | React 18 + TailwindCSS | Consistencia con TAUROS |
| UI Components | shadcn/ui | Accesible, dark mode nativo |
| API generación | Claude API (Anthropic) | Bloques, PRDs, prompts |
| Persistencia MVP | window.storage / localStorage | Sin backend |
| Export | JSZip | ZIP en browser |

## Fuera de scope (MVP)

- Comunicación directa entre APIs de agentes
- Ejecución real de código
- GitHub integration
- Autenticación / multi-usuario
- Mobile responsive

## Plantilla de Output Estructurado

```
# Output — BN-XXX
**Agente:** [nombre] | **LLM:** [ChatGPT/Gemini/Claude] | **Fecha:** [YYYY-MM-DD HH:MM]
## Status: [OK | CON ALERTAS | FALLO]
## Archivos creados/modificados
## Cambios técnicos
## Estado actual del proyecto
## Validaciones
## Decisiones tomadas
## Entrada para N+1
```

## Formato del Changelog

```
### [YYYY-MM-DD HH:MM] — [ACTOR] — [ACCIÓN]
**Bloque:** BN-XXX | **Status:** [anterior] → [nuevo]
**Detalle:** [qué pasó]
**Nota para N+1:** [contexto clave para el siguiente]
```

---
*Generado por: Claude (CTO) | Skills: doc-coauthoring + docx*
*Fecha: 2026-03-31*
