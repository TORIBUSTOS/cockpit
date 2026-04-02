# HASTUR — API Backend Documentation

**Versión**: 1.0
**Base URL**: `http://localhost:3001`
**Status**: ✅ COMPLETADO

---

## 📊 Resumen de Endpoints

### Health Check
- **GET** `/health` — Verificar estado del servidor y agentes

### Claude (Anthropic) — Motor de Ejecución
- **POST** `/api/claude/generate-block` — Generar bloques desde visión
- **POST** `/api/claude/execute` — Ejecutar bloques/prompts

### Rosario (OpenAI) — Arquitecto
- **POST** `/api/rosario/generate-blocks` — Generar arquitectura desde visión
- **POST** `/api/rosario/execute` — Ejecutar prompts con GPT-4o

### Gemini (Google) — Explorador
- **POST** `/api/gemini/explore` — Explorar opciones y prototipos
- **POST** `/api/gemini/execute` — Ejecutar prompts con Gemini

### Universal (Dispatcher)
- **POST** `/api/agent/execute` — Ruta unificada que despacha al agente correcto

---

## 📡 Endpoints Detallados

### 1️⃣ **GET /health**

**Descripción**: Verificar que el servidor está vivo y qué agentes están disponibles.

**Response**:
```json
{
  "status": "ok",
  "agents": {
    "claude": true,
    "rosario": true,
    "gemini": true
  },
  "timestamp": "2026-04-01T12:30:00Z"
}
```

---

### 2️⃣ **POST /api/claude/generate-block**

**Descripción**: Claude genera bloques a partir de una visión/idea.

**Headers**:
```
Content-Type: application/json
```

**Request Body**:
```json
{
  "vision": "Quiero un marketplace de diseñadores con OAuth2 y pagos Stripe"
}
```

**Response** (Success):
```json
{
  "success": true,
  "data": {
    "title": "API de Autenticación OAuth2",
    "description": "Implementar flujo OAuth2 con Google y GitHub",
    "instructions": "Usar librerías next-auth y passport para OAuth2..."
  }
}
```

**Response** (Error):
```json
{
  "success": false,
  "error": "ANTHROPIC_API_KEY not configured"
}
```

---

### 3️⃣ **POST /api/claude/execute**

**Descripción**: Claude ejecuta un prompt con contexto de system.

**Request Body**:
```json
{
  "prompt": "Escribí un validador de emails en TypeScript",
  "systemPrompt": "Sos un ingeniero backend experto. Respondé con código limpio y comentado."
}
```

**Response** (Success):
```json
{
  "success": true,
  "output": "```typescript\nexport function validateEmail(email: string): boolean {\n  const regex = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/\n  return regex.test(email)\n}\n```"
}
```

---

### 4️⃣ **POST /api/rosario/generate-blocks**

**Descripción**: Rosario (ChatGPT) genera bloques arquitectónicos estructurados.

**Request Body**:
```json
{
  "vision": "Quiero un SaaS de analytics para startups",
  "systemPrompt": "(opcional) Custom prompt para Rosario"
}
```

**Response** (Success):
```json
{
  "success": true,
  "data": {
    "prd": "SaaS de analytics que permite a startups monitorear KPIs en tiempo real",
    "blocks": [
      {
        "title": "Setup base de datos",
        "agent": "claude",
        "instructions": "Crear esquema de PostgreSQL para eventos y usuarios",
        "priority": "high"
      },
      {
        "title": "API REST endpoints",
        "agent": "claude",
        "instructions": "Implementar endpoints GET/POST para analytics",
        "priority": "high"
      },
      {
        "title": "Dashboard frontend",
        "agent": "gemini",
        "instructions": "Prototipar dashboard con gráficos de datos",
        "priority": "medium"
      }
    ]
  }
}
```

---

### 5️⃣ **POST /api/rosario/execute**

**Descripción**: Rosario ejecuta un prompt con GPT-4o.

**Request Body**:
```json
{
  "prompt": "Analiza este JSON y dame 3 optimizaciones posibles: {...}",
  "systemPrompt": "Sos un arquitecto de software senior"
}
```

**Response** (Success):
```json
{
  "success": true,
  "output": "1. Implementar caché Redis para queries frecuentes...\n2. Usar índices de base de datos para mejorar performance...\n3. Separar en microservicios la lógica de reportes..."
}
```

---

### 6️⃣ **POST /api/gemini/explore**

**Descripción**: Gemini explora opciones, patrones y prototipos.

**Request Body**:
```json
{
  "prompt": "¿Qué frameworks frontend son mejores para un dashboard real-time?"
}
```

**Response** (Success):
```json
{
  "success": true,
  "output": "Analizando opciones:\n\n1. React + D3.js\n   Ventajas: Flexible, comunidad grande\n   Desventajas: Curva de aprendizaje\n\n2. Vue + Chart.js\n   Ventajas: Sintaxis limpia, rápido\n   Desventajas: Menos opciones de gráficos avanzados\n\n3. Svelte + Recharts\n   Ventajas: Performance, código conciso\n   Desventajas: Comunidad más pequeña\n\nRecomendación: React + D3.js para máxima flexibilidad"
}
```

---

### 7️⃣ **POST /api/gemini/execute**

**Descripción**: Gemini ejecuta un prompt para desarrollo/análisis.

**Request Body**:
```json
{
  "prompt": "Crea un plan de testing para una API REST",
  "systemPrompt": "Sos un QA engineer expert en testing"
}
```

**Response** (Success):
```json
{
  "success": true,
  "output": "Plan de Testing:\n\n1. Unit Tests\n   - Validación de entrada\n   - Lógica de negocio\n   - Manejo de errores\n\n2. Integration Tests\n   - Endpoints con BD\n   - Autenticación\n   - Validaciones\n\n3. Load Testing\n   - 1000 req/seg\n   - Tiempo de respuesta <200ms"
}
```

---

### 8️⃣ **POST /api/agent/execute** (Universal)

**Descripción**: Despacha automáticamente al agente correcto basado en el parámetro `agent`.

**Request Body**:
```json
{
  "agent": "claude",
  "prompt": "Genera un componente React para un botón con loading state",
  "systemPrompt": "(opcional) Custom system prompt"
}
```

**Response** (Success):
```json
{
  "success": true,
  "output": "```typescript\nexport function Button({ loading, ...props }) {\n  return <button disabled={loading} {...props}>{loading ? '⏳' : props.children}</button>\n}\n```"
}
```

**Response** (Error - Agente no reconocido):
```json
{
  "error": "Agente \"invalid\" no reconocido. Opciones: claude, rosario, gemini"
}
```

---

## 🔑 Variables de Entorno Requeridas

```env
# Claude (Anthropic)
ANTHROPIC_API_KEY=sk-ant-...

# Rosario (OpenAI)
OPENAI_API_KEY=sk-proj-...

# Gemini (Google)
GOOGLE_API_KEY=AIza...

# Server
PORT=3001
NODE_ENV=development
```

---

## 🚀 Cómo Iniciar el Backend

```bash
cd src
npm install
npm run dev:server
```

**Output esperado**:
```
🐂 HASTUR — Backend Multi-Agente
─────────────────────────────────────────
  Claude  (Anthropic): ✅
  Rosario (OpenAI):    ✅
  Gemini  (Google):    ✅
─────────────────────────────────────────

✅ Server: http://localhost:3001
─────────────────────────────────────────
  Endpoints:
  GET  /health
  POST /api/agent/execute        ← Ruta universal
  POST /api/claude/execute
  POST /api/claude/generate-block
  POST /api/rosario/execute
  POST /api/rosario/generate-blocks
  POST /api/gemini/execute
  POST /api/gemini/explore
```

---

## 📝 Ejemplos de Uso desde Frontend

### Ejemplo 1: Generar bloques con Claude
```typescript
const response = await fetch('http://localhost:3001/api/claude/generate-block', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    vision: 'Necesito una API REST escalable'
  })
})
const { success, data } = await response.json()
```

### Ejemplo 2: Usar ruta universal
```typescript
const response = await fetch('http://localhost:3001/api/agent/execute', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    agent: 'rosario',
    prompt: 'Diseña la arquitectura para un e-commerce'
  })
})
```

---

## ✅ Checklist de Deployment

- [ ] `.env` configurado con las 3 API keys
- [ ] Backend ejecutándose en `localhost:3001`
- [ ] Frontend ejecutándose en `localhost:5160`
- [ ] `/health` endpoint retorna status ✅ para los 3 agentes
- [ ] Testeados los 7 endpoints con Postman o curl
- [ ] Logs muestran ejecuciones de agentes sin errores

---

## 🐛 Troubleshooting

### "API key no configurada"
```
❌ OpenAI API key no configurada. Agregá OPENAI_API_KEY al .env
```
**Solución**: Agregar `OPENAI_API_KEY` al archivo `.env` en la raíz del proyecto.

### "Error de conexión"
```
Error: fetch failed - ECONNREFUSED localhost:3001
```
**Solución**: Iniciar backend con `npm run dev:server` en otra terminal.

### "Timeout en requests"
```
Error: Request timeout after 30000ms
```
**Solución**: Los modelos pueden tardar. Las respuestas grandes pueden tomar 10-30 segundos.

---

## 📊 Performance

| Endpoint | Agent | Tiempo Típico | Tokens Max |
|----------|-------|--------------|-----------|
| `/api/claude/generate-block` | Claude | 5-15s | 2048 |
| `/api/claude/execute` | Claude | 5-30s | 4096 |
| `/api/rosario/generate-blocks` | GPT-4o | 10-20s | 4096 |
| `/api/rosario/execute` | GPT-4o | 5-15s | 4096 |
| `/api/gemini/explore` | Gemini 2.0 | 3-10s | unlimited |
| `/api/gemini/execute` | Gemini 2.0 | 3-10s | unlimited |

---

**Última actualización**: 2026-04-01
**Status**: ✅ Completado y documentado
