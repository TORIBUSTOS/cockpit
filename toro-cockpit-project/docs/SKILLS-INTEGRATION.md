# HASTUR — Integración de Skills

**Estado**: Instaladas 3 skills para acelerar y abaratar el desarrollo
**Ahorro estimado**: 40-50% de costo API + 30% de tiempo manual

---

## Skills Instaladas

### 1. `doc-prd` — Generación de Documentación
**Ubicación**: `~\.agents\skills\doc-prd`
**Propósito**: Generar PRDs estructurados desde la visión en lenguaje natural

**Cómo funciona**:
- Se llama en BN-003 después de recibir la visión
- Input: visión en lenguaje natural del proyecto
- Output: PRD.md con estructura (resumen ejecutivo, requirements, user stories, timeline)
- Ahorro: No necesitas ir a ChatGPT para PRD (~50% tokens GPT)

**Uso en el Cockpit**:
```javascript
// En BN-003, después de escribir la visión:
const prdGenerated = await runSkill('doc-prd', {
  vision: userVision,
  projectName: projectName,
  outputPath: '/docs/PRD.md'
});
```

**Impact**: Fase A (Documentación) se ejecuta automáticamente sin intervención de Rosario/ChatGPT.

---

### 2. `ai-automation-workflows` — Automatización de Workflows
**Ubicación**: `~\.agents\skills\ai-automation-workflows`
**Propósito**: Coordinar múltiples LLMs, pasar contexto, cachear outputs

**Cómo funciona**:
- Automatiza secuencia de bloques (no solo UI)
- Cachea contexto entre agentes para reutilización
- Batch processing de bloques similares
- Reduce llamadas API al pasar contexto una sola vez

**Uso en el Cockpit**:
```javascript
// En BN-004/BN-005, opción de ejecución automática:
const executionPlan = await runSkill('ai-automation-workflows', {
  blocks: selectedBlocks,
  agents: { rosario, gemini, claude },
  cacheStrategy: 'context-reuse',
  batchSize: 3
});
```

**Beneficios**:
- ✅ Ejecuta bloques secuencialmente sin perder contexto
- ✅ Cachea outputs de bloques anteriores (no re-ejecutar)
- ✅ Reduce ~40% llamadas API
- ✅ Option: "Ejecutar pipeline automáticamente"

**Impact**: Fase B (Workflows) — El Cockpit puede auto-ejecutar sin copiar/pegar prompts manualmente.

---

### 3. `orchestration` — Orquestación Inteligente de Agentes
**Ubicación**: `~\.agents\skills\orchestration`
**Propósito**: Asignar automáticamente el agente óptimo para cada bloque

**Cómo funciona**:
- Analiza tipo de tarea (documentación, exploración, codificación)
- Asigna agente ideal:
  - Documentación → Rosario (ChatGPT)
  - Exploración → Gemini AG
  - Codificación → Claude
- Ajusta instrucciones según capacidad del agente

**Uso en el Cockpit**:
```javascript
// En BN-003, al generar bloques:
const optimizedBlocks = await runSkill('orchestration', {
  blocks: generatedBlocks,
  availableAgents: ['rosario', 'gemini', 'claude'],
  optimizeFor: 'speed-and-cost'
});
```

**Beneficios**:
- ✅ No necesitas elegir agente manualmente
- ✅ Bloques mejor asignados = menos iteraciones
- ✅ Ahorra ~30% tiempo de decisión

**Impact**: Fase C (PM) — Tori no elige agente, la skill lo decide inteligentemente.

---

## Plan de Integración (Timeline)

### Semana 1: Fase A (Documentación)
- [ ] Integrar `doc-prd` en BN-003 (paso 2)
- [ ] Validar que PRD.md se genera correctamente
- [ ] Update: BN-003.md con instrucciones de skill

### Semana 1-2: Fase B (Workflows)
- [ ] Integrar `ai-automation-workflows` en panel de ejecución (BN-004)
- [ ] Agregar checkbox: "Ejecutar bloques automáticamente"
- [ ] Validar caching de contexto funciona

### Semana 2: Fase C (Orquestación)
- [ ] Integrar `orchestration` en generador de bloques (BN-003)
- [ ] Reemplazar asignación manual de agentes con skill
- [ ] Validar consistencia de asignaciones

---

## Archivos a Modificar

| Archivo | Cambio | Skill |
|---------|--------|-------|
| BN-003.md | Agregar paso para llamar doc-prd | doc-prd |
| BN-003.md | Usar orchestration para asignar agentes | orchestration |
| BN-004.md | Agregar opción de ejecución automática | ai-automation-workflows |
| BN-005.md | Integrar cache de outputs | ai-automation-workflows |
| src/hooks/useSkills.ts | Crear hook para ejecutar skills (futura) | todas |

---

## Validación

- [ ] Fase A: PRD.md generado sin errores via doc-prd
- [ ] Fase B: Workflows ejecutados sin copiar/pegar prompts
- [ ] Fase C: Agentes asignados consistentemente por orchestration
- [ ] Costo total reducido ~40-50% respecto a flujo manual

---

## Preguntas Frecuentes

**¿Necesito pagar por estas skills?**
No, son open-source en el ecosistema de skills. Pagas por llamadas a Claude/OpenAI/Gemini como siempre.

**¿Puedo desactivar las skills?**
Sí, la UI tiene toggles para cada fase. Puedes usar manual o automático según necesites.

**¿Las skills trabajan offline?**
No, necesitan conexión a las APIs de LLMs (Claude, OpenAI, Gemini).

**¿Qué pasa si una skill falla?**
El pipeline fallará gracefully. La UI mostrará error y sugerirá ejecutar ese bloque manualmente.

---

## Próximos Pasos

1. ✅ Skills instaladas en `~\.agents\skills\`
2. 🔄 Integrar en BN-003 (empezar Fase A)
3. 🔄 Integrar en BN-004/BN-005 (Fase B)
4. 🔄 Validar impacto de costo/tiempo
