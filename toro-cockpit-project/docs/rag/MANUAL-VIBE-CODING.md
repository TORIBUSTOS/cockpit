# Manual de TORO Vibe Coding

> Guía operativa completa del método TORO para orquestación de agentes IA en desarrollo de software.

---

## Qué es Vibe Coding

Vibe coding es programar con inteligencia artificial sin necesariamente saber programar en el sentido tradicional. Vos ponés la visión, la dirección y las decisiones — los agentes de IA escriben el código, exploran las opciones y ejecutan las tareas técnicas.

TORO Vibe Coding es un método estructurado para que esto no sea un caos. En vez de chatear con un modelo y rezar que salga algo útil, tenés un sistema de bloques, agentes con roles definidos, changelog vivo y trazabilidad completa.

---

## El Flujo Completo

### Fase 1: Visión

Todo arranca con una idea en lenguaje natural. No hace falta que sea técnica. Puede ser:

> "Quiero una app para gestionar los turnos de mi peluquería. Que los clientes puedan reservar online, que me mande notificaciones, y que tenga un dashboard donde vea la agenda del día."

Esta visión se escribe en el **Panel de Visión** del Cockpit (vista Orquestar). Al guardar, se genera `vision.md` que queda como referencia permanente del proyecto.

### Fase 2: Descomposición

La visión se envía a **Rosario** (el Arquitecto). Rosario analiza la visión y genera:

1. **PRD resumido** — Problema, objetivo, usuarios, criterios de éxito
2. **Bloques negros** — Tareas individuales ejecutables, ordenadas por dependencia

Ejemplo de bloques generados:
```
BN-001: Setup del proyecto (React + Node + PostgreSQL)
BN-002: Modelo de datos (clientes, turnos, servicios)
BN-003: API REST de turnos (CRUD completo)
BN-004: Frontend - Pantalla de reserva del cliente
BN-005: Sistema de notificaciones (email + push)
BN-006: Dashboard del administrador
```

Cada bloque tiene: ID único, título, agente sugerido, instrucciones paso-a-paso, y criterios de validación.

### Fase 3: Ejecución

Los bloques se ejecutan uno por uno (o en paralelo si son independientes). El flujo por bloque es:

```
1. Abrí el bloque en la Cola de Trabajo
2. Cliqueá "Copiar Prompt" → se copia el prompt completo al clipboard
3. Pegá el prompt en la ventana del agente correspondiente (ChatGPT, Gemini, Claude)
4. Esperá que el agente trabaje y devuelva el output
5. Copiá el output del agente
6. Volvé al Cockpit → cliqueá "Pegar Output" en el bloque
7. Seleccioná el resultado: Revisión / Completado / Fallido
8. El changelog se actualiza automáticamente
```

### Fase 4: Revisión

Antes de marcar un bloque como "completado", Tori revisa:

- ¿El output cumple con las instrucciones del bloque?
- ¿Los archivos creados existen y funcionan?
- ¿Las decisiones tomadas tienen sentido?
- ¿La "Entrada para N+1" es clara para el siguiente bloque?

Si algo no cierra, el bloque vuelve a estado "pendiente" con nuevas instrucciones.

### Fase 5: Iteración

Cuando todos los bloques de una fase están completados:

1. Exportar ZIP del proyecto (botón en vista Docs)
2. Revisar el progreso general
3. Si hace falta otra ronda, escribir nueva visión o ajustar bloques existentes
4. Repetir desde Fase 2

---

## Los Agentes — Quién Hace Qué

### Rosario — El Arquitecto
**LLM:** ChatGPT
**Cuándo usarlo:** Al inicio de un proyecto o fase nueva. Cuando necesitás planificar antes de ejecutar.

**Lo que hace bien:**
- Tomar una idea vaga y convertirla en plan ejecutable
- Generar PRDs estructurados
- Descomponer problemas grandes en bloques chicos
- Priorizar por dependencias

**Lo que NO hace bien:**
- Escribir código final listo para producción
- Tomar decisiones sin directivas claras

**Prompt de ejemplo:**
> "Tengo esta visión: [visión]. Necesito que generes un PRD y lo descompongas en bloques negros ejecutables."

---

### Gemini — El Explorador
**LLM:** Gemini
**Cuándo usarlo:** Cuando hay múltiples opciones y no sabés cuál elegir. Antes de comprometerte con una solución.

**Lo que hace bien:**
- Comparar librerías, frameworks, enfoques
- Prototipar rápido para validar ideas
- Investigar estado del arte
- Dar pros y contras de cada opción

**Lo que NO hace bien:**
- Tomar la decisión final (eso lo hace Tori)
- Escribir implementaciones completas

**Prompt de ejemplo:**
> "Necesito un sistema de autenticación. Comparame: JWT vs Session, Passport vs custom, OAuth sí o no. Dame pros/contras y recomendación."

---

### Claude — El Motor
**LLM:** Claude
**Cuándo usarlo:** Cuando ya sabés qué hay que hacer y necesitás que se haga bien. Para implementación final.

**Lo que hace bien:**
- Escribir código limpio, tipado y sin TODOs
- Implementar soluciones completas de punta a punta
- Seguir instrucciones técnicas al pie de la letra
- Generar outputs estructurados impecables

**Lo que NO hace bien:**
- Explorar sin dirección clara
- Trabajar con instrucciones ambiguas

**Prompt de ejemplo:**
> "Implementá el endpoint REST de turnos según estas specs: [bloque completo con instrucciones]"

---

### Tori — El Director (vos)
**Herramienta:** HASTUR
**Siempre:** Sos el que define la visión, asigna trabajo, revisa resultados y toma decisiones.

**Tus responsabilidades:**
- Escribir la visión del proyecto
- Revisar y aprobar/rechazar outputs
- Tomar decisiones técnicas cuando hay opciones
- Mantener el changelog actualizado
- Exportar el proyecto regularmente

---

## Buenas Prácticas

### Escribir Buenas Visiones

**Malo:**
> "Haceme una app"

**Bueno:**
> "Quiero una app de gestión de inventario para una ferretería. Debe tener: catálogo de productos con foto y precio, sistema de stock con alertas cuando queda poco, facturación básica, y un dashboard con ventas del día/semana/mes. Stack: React frontend, Node backend, PostgreSQL. El usuario es el dueño del local que no es técnico."

Cuanto más contexto le des a la visión, mejores van a ser los bloques que genere Rosario.

### Escribir Buenas Instrucciones de Bloque

**Malo:**
> "Hacé el login"

**Bueno:**
> "Implementá el sistema de autenticación:
> 1. Endpoint POST /api/auth/login que recibe email + password
> 2. Validar contra la tabla 'users' de PostgreSQL
> 3. Generar JWT con expiración de 24hs
> 4. Endpoint POST /api/auth/register con validación de email único
> 5. Middleware de autenticación para rutas protegidas
> 6. Tests unitarios para cada endpoint
> Stack: Express + pg + jsonwebtoken + bcrypt"

### Revisar Outputs

No aceptes a ciegas. Antes de marcar completado:
- ¿El código compila sin errores?
- ¿Los tests pasan?
- ¿Se respetó el stack definido?
- ¿La "Entrada para N+1" tiene sentido?

### Cuándo Exportar

- Al terminar cada fase del proyecto
- Antes de tomar una decisión grande que podría salir mal
- Al final de cada jornada de trabajo
- Cuando sentís que el proyecto está en un buen estado

---

## Flujo de un Proyecto Real — Ejemplo

```
DÍA 1 (45 minutos)
├── Escribir visión en el Cockpit
├── Enviar a Rosario → genera PRD + 6 bloques
├── Revisar bloques, ajustar instrucciones
└── Exportar ZIP v0.1

DÍA 2 (2 horas)
├── BN-001: Setup → Claude → Completado ✅
├── BN-002: Modelo de datos → Claude → Completado ✅
├── BN-003: API REST → Claude → Revisión 👁
│   └── Output tenía un bug → devuelto con instrucciones
└── Exportar ZIP v0.2

DÍA 3 (2 horas)
├── BN-003: Fix del bug → Claude → Completado ✅
├── BN-004: Frontend → Gemini exploró opciones → Claude implementó → Completado ✅
├── BN-005: Notificaciones → Claude → Completado ✅
└── Exportar ZIP v0.3

DÍA 4 (1 hora)
├── BN-006: Dashboard → Claude → Completado ✅
├── Revisión general del proyecto
├── Exportar ZIP final
└── Proyecto terminado 🎉
```

Total: ~6 horas de trabajo del Director para un MVP funcional.

---

## Errores Comunes

| Error | Por qué pasa | Cómo evitarlo |
|-------|--------------|---------------|
| Bloques demasiado grandes | Querés hacer todo en uno | Partí en bloques de máximo 1-2 horas de trabajo |
| Output sin estructura | No usaste "Copiar Prompt" | Siempre usá el botón, nunca tires el bloque pelado |
| Contexto perdido entre sesiones | No exportaste ni actualizaste changelog | Exportá ZIP al final de cada sesión |
| Agente equivocado para la tarea | Le diste exploración a Claude o implementación a Gemini | Revisá la tabla de roles antes de asignar |
| Decisiones no documentadas | "Ya me voy a acordar" | No, no te vas a acordar. Documentá ahora |

---

## Glosario

| Término | Significado |
|---------|-------------|
| **Bloque Negro (BN)** | Unidad mínima de trabajo ejecutable por un agente |
| **Visión** | Descripción en lenguaje natural de lo que querés construir |
| **PRD** | Product Requirements Document — especificación formal del proyecto |
| **Output Estructurado** | Resultado de un agente con formato estándar |
| **Changelog** | Registro cronológico de todo lo que pasó en el proyecto |
| **N+1** | El siguiente bloque o paso después del actual |
| **Cockpit** | La interfaz web desde donde se orquesta todo |
| **Sprint** | Conjunto de bloques que se ejecutan en una ronda |

---

*Este manual es parte de la base de conocimiento RAG del HASTUR. Cualquier agente puede referenciarlo para entender cómo operar dentro del método.*
