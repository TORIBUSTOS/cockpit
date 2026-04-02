# Workflows TORO — Recetas de Operación

> Workflows paso-a-paso para las operaciones más comunes del Cockpit.
> Pensados para que Tori los siga sin pensar demasiado.

---

## WF-01: Arrancar un Proyecto Nuevo

**Cuándo:** Tenés una idea y querés convertirla en proyecto.

```
PASO 1 → Vista Proyectos → "Nuevo Proyecto"
         Ponele nombre, descripción corta, y el stack si ya lo sabés

PASO 2 → Vista Orquestar → Panel de Visión
         Escribí la visión completa en lenguaje natural
         Cuanto más detalle, mejores bloques genera Rosario

PASO 3 → Click "Guardar Visión"
         Se genera vision.md y queda en el changelog

PASO 4 → Click "Enviar a Rosario"
         Rosario analiza la visión y genera bloques

PASO 5 → Vista Trabajos → Revisá los bloques generados
         Ajustá instrucciones si hace falta
         Reasigná agentes si alguno no tiene sentido

PASO 6 → Vista Docs → "Exportar ZIP"
         Primer backup del proyecto recién nacido
```

**Resultado:** Proyecto con visión, bloques asignados y primer backup.

---

## WF-02: Ejecutar un Bloque

**Cuándo:** Hay un bloque en estado "pendiente" listo para ejecutar.

```
PASO 1 → Vista Trabajos → Encontrá el bloque
         Verificá que las instrucciones estén completas

PASO 2 → Click "Copiar Prompt" (ícono 📋 en el bloque)
         El Cockpit genera el prompt completo con:
         - System prompt del agente asignado
         - Instrucciones del bloque
         - Changelog reciente como contexto
         - Template de output esperado

PASO 3 → Abrí la ventana del agente correspondiente
         ChatGPT para Rosario, Gemini para Gemini, Claude para Claude

PASO 4 → Pegá el prompt y esperá la respuesta

PASO 5 → Copiá TODO el output del agente

PASO 6 → Volvé al Cockpit → Click "Pegar Output" (ícono 📥 en el bloque)
         Pegá el output en el modal
         Seleccioná el resultado:
           👁 Revisión → si querés revisarlo antes
           ✅ Completado → si está todo bien
           ❌ Fallido → si no sirvió

PASO 7 → El changelog se actualiza automáticamente
```

**Resultado:** Bloque ejecutado con output registrado y changelog actualizado.

---

## WF-03: Revisar y Corregir un Bloque Fallido

**Cuándo:** Un bloque está en "fallido" o el output no cumple las expectativas.

```
PASO 1 → Vista Trabajos → Abrí el bloque (click "Ver detalles")
         Leé el output que pegaste antes
         Identificá qué salió mal

PASO 2 → Click "Editar" (ícono ✏️)
         Agregá instrucciones correctivas al bloque:
         "CORRECCIÓN: El endpoint devuelve 500 cuando..."
         "FALTA: No implementó los tests de..."

PASO 3 → Opcional: Cambiá de agente si el actual no sirvió
         Si Claude no pudo, probá con Gemini para explorar alternativas

PASO 4 → Cambiá estado a "pendiente"
         Seguí WF-02 para re-ejecutar

PASO 5 → Cuando el output sea correcto → marcar como "completado"
```

**Resultado:** Bloque corregido y completado correctamente.

---

## WF-04: Explorar Antes de Decidir

**Cuándo:** Tenés que tomar una decisión técnica y no estás seguro.

```
PASO 1 → Creá un bloque de tipo exploración:
         Título: "Exploración: [tema]"
         Agente: Gemini
         Instrucciones:
           "Investigá las opciones para [tema].
            Compará al menos 3 alternativas.
            Dame pros/contras de cada una.
            Recomendá cuál elegir y por qué."

PASO 2 → Ejecutá el bloque con Gemini (WF-02)

PASO 3 → Leé el output de Gemini
         Tomá la decisión

PASO 4 → Registrá la decisión en el changelog:
         Actor: tori
         Acción: decisión-tomada
         Detalle: "Se eligió [opción] porque [razón]"

PASO 5 → Creá el bloque de implementación para Claude
         Incluí en las instrucciones: "Se decidió usar [opción] (ver DEC-XXX)"
```

**Resultado:** Decisión informada, documentada, y lista para implementar.

---

## WF-05: Exportar Proyecto Completo

**Cuándo:** Fin de fase, fin de día, o antes de algo arriesgado.

```
PASO 1 → Vista Docs → Revisá las estadísticas
         Verificá que el progreso tenga sentido

PASO 2 → Click "Exportar ZIP"
         Se genera un archivo .zip con toda la estructura:
         ├── docs/ (PRD, arquitectura, decisiones)
         ├── cockpit/ (project.json, bloques, outputs, log)
         └── README.md

PASO 3 → Guardá el ZIP en una carpeta con fecha:
         proyecto-2026-04-01-v1.zip

PASO 4 → Opcional: Exportar JSON o Markdown para referencia rápida
```

**Resultado:** Backup completo del proyecto en un archivo portátil.

---

## WF-06: Retomar un Proyecto Después de Días

**Cuándo:** Volvés a trabajar en un proyecto que dejaste hace días.

```
PASO 1 → Vista Proyectos → Seleccioná el proyecto

PASO 2 → Vista Docs → Leé el changelog
         Las últimas 10-20 entradas te dicen dónde quedaste

PASO 3 → Buscá entradas con "noteForNext"
         Esas son las notas que el agente anterior dejó para vos

PASO 4 → Vista Trabajos → Revisá bloques pendientes
         ¿Hay bloques en "revisión"? → Revisalos primero
         ¿Hay bloques "fallidos"? → Corregí con WF-03
         ¿Hay bloques "pendientes"? → Ejecutá con WF-02

PASO 5 → Si necesitás agregar bloques nuevos → Vista Orquestar
         Escribí nueva visión parcial o ajustá la existente
```

**Resultado:** Contexto recuperado y listo para seguir trabajando.

---

## WF-07: Agregar un Bloque Manual

**Cuándo:** Necesitás un bloque específico que Rosario no generó.

```
PASO 1 → Vista Trabajos → El bloque se crea desde la edición
         Duplicá un bloque existente como base (ícono 📋)
         O usá el flujo de Orquestar para generar uno nuevo

PASO 2 → Editá el bloque duplicado:
         - Cambiá el título
         - Reescribí las instrucciones
         - Asigná el agente correcto

PASO 3 → Ponelo en estado "pendiente"

PASO 4 → Ejecutá normalmente con WF-02
```

---

## WF-08: Sesión de Trabajo Típica (2 horas)

**Cuándo:** Sentarte a laburar con el Cockpit.

```
MINUTO 0-5: Retomar contexto (WF-06)
            Leé changelog, revisá pendientes

MINUTO 5-15: Planificar la sesión
             Elegí 2-4 bloques para ejecutar hoy
             Priorizá por dependencias

MINUTO 15-90: Ejecutar bloques (WF-02 en loop)
              Bloque 1 → Copiar prompt → Agente → Pegar output
              Bloque 2 → Copiar prompt → Agente → Pegar output
              Bloque 3 → Copiar prompt → Agente → Pegar output

MINUTO 90-110: Revisión
               Revisá los outputs pendientes
               Corregí lo que haga falta (WF-03)

MINUTO 110-120: Cierre
                Exportá ZIP (WF-05)
                Revisá el progreso general
                Anotá en el changelog qué queda para la próxima
```

**Resultado:** 2-4 bloques completados, proyecto documentado, backup hecho.

---

## Tabla Rápida de Workflows

| WF | Nombre | Cuándo | Tiempo |
|----|--------|--------|--------|
| WF-01 | Arrancar proyecto | Idea nueva | 15 min |
| WF-02 | Ejecutar bloque | Bloque pendiente | 10-30 min |
| WF-03 | Corregir fallido | Output malo | 15-30 min |
| WF-04 | Explorar opciones | Decisión pendiente | 20-40 min |
| WF-05 | Exportar proyecto | Fin de fase/día | 2 min |
| WF-06 | Retomar proyecto | Después de pausa | 5-10 min |
| WF-07 | Bloque manual | Tarea no planificada | 5 min |
| WF-08 | Sesión completa | Día de trabajo | 2 horas |

---

*Estos workflows son la receta. Seguílos al pie de la letra las primeras veces. Cuando los tengas internalizados, los vas a adaptar a tu ritmo. Pero nunca te saltees el changelog ni el export.*
