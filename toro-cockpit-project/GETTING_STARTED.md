# GETTING STARTED — HASTUR

Guía rápida para ejecutar el proyecto.

---

## ✅ Requisitos Previos

- **Node.js** v18+ (verificar: `node --version`)
- **npm** v9+ (verificar: `npm --version`)
- **Git** (verificar: `git --version`)
- **API Keys** (ver más abajo)

---

## 🚀 Instalación Rápida (5 minutos)

### Paso 1: Clonar o preparar el proyecto

```bash
cd toro-cockpit-project
cd src
```

### Paso 2: Variables de Entorno

Crear archivo `.env` en `src/`:

```env
# Anthropic (Claude)
ANTHROPIC_API_KEY=sk-ant-...

# OpenAI (Rosario)
OPENAI_API_KEY=sk-proj-...

# Google (Gemini)
GOOGLE_API_KEY=AIza...

# Server
PORT=3001
NODE_ENV=development
```

**¿De dónde obtener las keys?**
- **Anthropic:** https://console.anthropic.com/
- **OpenAI:** https://platform.openai.com/
- **Google:** https://aistudio.google.com/

### Paso 3: Instalar Dependencias

```bash
npm install
```

### Paso 4: Ejecutar Frontend + Backend

**Terminal 1 - Frontend:**
```bash
npm run dev
```
Acceso: http://localhost:5160

**Terminal 2 - Backend:**
```bash
npm run dev:server
```
Acceso: http://localhost:3001

---

## 📋 Verificar que Todo Funciona

### 1. Health Check del Backend

```bash
curl http://localhost:3001/health
```

Debería responder:
```json
{
  "status": "ok",
  "agents": {
    "claude": true,
    "rosario": true,
    "gemini": true
  },
  "timestamp": "2026-04-01T12:00:00Z"
}
```

### 2. Frontend Cargado

Visitar: http://localhost:5160

Debería mostrar:
- ✅ Activity bar (4 iconos: Orquestar, Trabajos, Docs, Temas)
- ✅ Top bar (logo HASTUR)
- ✅ Vista actual (Orquestar con textarea)
- ✅ Terminal colapsable

### 3. Probar Generación de Bloques

1. Ir a "Orquestar" (primera vista)
2. Escribir en textarea:
   ```
   Quiero un API REST para una biblioteca digital
   con autenticación JWT, búsqueda Elasticsearch,
   y pagos con Stripe
   ```
3. Presionar Cmd+Enter (Mac) o Ctrl+Enter (Windows)
4. Esperar ~10-30 segundos
5. ✅ Deberían aparecer bloques en "Trabajos"

---

## 🎯 First 5 Minutes Walkthrough

### 1. Crear un Proyecto
- Ir a "Orquestar"
- Escribir tu idea
- Presionar Cmd+Enter
- Claude genera bloques automáticamente

### 2. Ver Pipeline
- Ir a "Trabajos"
- Ver bloques generados en columnas
- Hacer drag & drop entre estados

### 3. Ejecutar un Bloque
- Click en bloque
- Click botón "Ejecutar"
- Agente ejecuta (10-30 segundos)
- Click "F5" para pegar output
- Marcar como "Completado"

### 4. Personalizar Tema
- Ir a "Temas"
- Cambiar colores, espacios, tipografía
- Ver cambios en tiempo real
- Probar presets (Default, Dark, Cyberpunk, Ocean)

---

## 🔧 Comandos Disponibles

```bash
# Frontend
npm run dev              # Desarrollo (hot reload)
npm run build           # Build para producción
npm run preview         # Preview del build
npm run lint            # Verificar código

# Backend
npm run dev:server      # Servidor en desarrollo
npm run build:server    # Build backend
npm start               # Ejecutar backend

# Ambos
npm install            # Instalar dependencias
npm update             # Actualizar dependencias
```

---

## 📁 Estructura de Carpetas Clave

```
toro-cockpit-project/
├── src/
│   ├── src/
│   │   ├── views/          (Orquestar, Trabajos, Docs, Temas)
│   │   ├── components/     (BlockCard, FilterBar, Modals)
│   │   ├── design/         (Tema reactivo)
│   │   ├── hooks/          (useDesignTokens, useExecutor, etc.)
│   │   ├── store/          (localStorage CRUD)
│   │   └── config/         (agents.ts system prompts)
│   │
│   ├── server.ts           (Backend Express)
│   ├── package.json
│   └── .env               (API KEYS)
│
├── cockpit/
│   ├── PRD.md             (Product Req. Document)
│   ├── API_DOCUMENTATION.md
│   └── blocks/            (BN-001 a BN-006)
│
├── README.md              (Overview)
├── GETTING_STARTED.md     (Este archivo)
├── ARCHITECTURE.md        (Diagrama técnico)
├── CHANGELOG.md           (Historial)
└── ROADMAP.md             (Futuro)
```

---

## 🐛 Troubleshooting

### Error: "Cannot find module 'react'"
```bash
rm -rf node_modules package-lock.json
npm install
```

### Error: "ANTHROPIC_API_KEY not configured"
- Verificar que .env existe en `src/`
- Verificar que tiene `ANTHROPIC_API_KEY=sk-ant-...`
- Reiniciar backend: Ctrl+C y `npm run dev:server`

### Error: "Port 5160 already in use"
- Kill el proceso: `lsof -i :5160` (Mac/Linux)
- O cambiar puerto en `vite.config.ts` (línea `port: 5160`)

### Error: "Port 3001 already in use"
- Kill el proceso: `lsof -i :3001` (Mac/Linux)
- O cambiar `PORT` en `.env`

### Error: "Cannot GET /health"
- Verificar que backend está corriendo (`npm run dev:server`)
- Verificar puerto 3001
- Ver logs del servidor

---

## 📱 URLs Importantes

| Servicio | URL | Notas |
|----------|-----|-------|
| Frontend | http://localhost:5160 | Vite dev server |
| Backend | http://localhost:3001 | Express server |
| Health | http://localhost:3001/health | Verifica agentes |
| Anthropic | https://console.anthropic.com | API keys |
| OpenAI | https://platform.openai.com | API keys |
| Google AI | https://aistudio.google.com | API keys |

---

## 🎓 Próximos Pasos Recomendados

1. **Completar la guía:** Ver [README.md](README.md)
2. **Entender arquitectura:** Ver [ARCHITECTURE.md](ARCHITECTURE.md)
3. **Ver historial:** Ver [CHANGELOG.md](CHANGELOG.md)
4. **Roadmap futuro:** Ver [ROADMAP.md](ROADMAP.md)
5. **API endpoints:** Ver [cockpit/API_DOCUMENTATION.md](cockpit/API_DOCUMENTATION.md)

---

## ✅ Verificación Final

- [x] Código descargado/preparado
- [x] Node.js v18+ instalado
- [x] .env configurado con API keys
- [x] `npm install` completado
- [x] Frontend corriendo en 5160
- [x] Backend corriendo en 3001
- [x] /health endpoint responde
- [x] Puedes escribir una visión
- [x] Se generan bloques correctamente
- [x] Kanban funciona con drag & drop

**Si todo está ✅, estás listo para usar HASTUR!**

---

**Última actualización:** 2026-04-01
**Status:** MVP COMPLETADO Y LISTO
**Problemas?** Verificar logs en terminal
