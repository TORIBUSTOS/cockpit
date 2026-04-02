# Leyes TORO — Reglas de Orquestación

> Estas leyes son el marco operativo de todo proyecto gestionado con HASTUR.
> Todo agente que participe debe leerlas antes de ejecutar su primer bloque.

---

## LEY 1: El Repositorio es la Fuente de Verdad

Los agentes no se comunican entre sí. Nunca. El único canal de información es el repositorio de archivos y el changelog del Cockpit. Si no está escrito, no existe. Si no está en el changelog, no pasó.

**Consecuencia directa:** Cada output debe ser autocontenido. El agente que lee un output tiene que poder entender qué se hizo sin preguntarle al que lo escribió.

---

## LEY 2: El Director Orquesta, No Ejecuta

Tori (el Director) define la visión, asigna bloques, revisa outputs y toma decisiones. No escribe código. No corrige errores directamente. Si algo está mal, devuelve el bloque al agente con instrucciones claras de qué corregir.

**Consecuencia directa:** Los bloques deben tener instrucciones tan claras que cualquier agente las pueda ejecutar sin contexto adicional verbal.

---

## LEY 3: Un Bloque, Una Responsabilidad

Cada bloque negro resuelve exactamente una cosa. Si un bloque tiene dos objetivos distintos, se parte en dos bloques. No hay excepciones. Un bloque que intenta hacer todo termina sin hacer nada bien.

**Consecuencia directa:** Si el output de un bloque incluye cosas que no estaban en las instrucciones, hay que separar eso en un bloque nuevo.

---

## LEY 4: El Output Estructurado es Obligatorio

Todo agente que completa un bloque genera un output con este formato mínimo:

```
# Output — BN-XXX
**Agente:** [nombre] | **LLM:** [modelo] | **Fecha:** [fecha]
## Status: [OK | CON ALERTAS | FALLO]
## Archivos creados/modificados
## Cambios técnicos
## Decisiones tomadas
## Entrada para N+1
```

Sin output estructurado, el bloque no se puede marcar como completado. Punto.

**Consecuencia directa:** El campo "Entrada para N+1" es sagrado. Es el puente entre un bloque y el siguiente. Si no sabés qué poner ahí, es que no terminaste bien el bloque.

---

## LEY 5: El Changelog es Memoria Viva

Cada acción significativa genera una entrada de changelog con timestamp, actor, acción y detalle. El changelog no se edita, no se borra, no se modifica. Es append-only. Cualquier agente que arranque un bloque nuevo debe leer las últimas 10-20 entradas para entender dónde está parado el proyecto.

**Consecuencia directa:** Si perdés el changelog, perdés la historia del proyecto. Exportalo seguido.

---

## LEY 6: Las Decisiones se Documentan

Toda decisión técnica o de diseño que impacte el proyecto se registra como decisión en el Cockpit. No importa si parece obvia en el momento — en tres semanas no te vas a acordar por qué elegiste PostgreSQL en vez de MongoDB.

Formato mínimo:
```
## DEC-XXX: [Título]
**Fecha:** [fecha] | **Actor:** [quién decidió]
**Contexto:** [por qué surgió la decisión]
**Opción elegida:** [qué se decidió]
**Alternativas consideradas:** [qué se descartó y por qué]
**Consecuencias:** [qué impacta esta decisión]
```

---

## LEY 7: Los Agentes Tienen Roles Fijos

| Agente | Rol | Qué Hace | Qué NO Hace |
|--------|-----|----------|-------------|
| **Rosario** | Arquitecto | Genera PRDs, descompone visiones en bloques, planifica | No escribe código final |
| **Gemini** | Explorador | Investiga opciones, prototipa, compara alternativas | No toma decisiones finales |
| **Claude** | Motor | Implementa soluciones completas y listas para producción | No explora sin dirección |
| **Tori** | Director | Define visión, asigna bloques, revisa, decide | No ejecuta bloques |

**Consecuencia directa:** Si le mandás a Claude un bloque de exploración, va a querer implementar. Si le mandás a Gemini un bloque de implementación, va a explorar de más. Usá el agente correcto para cada tipo de tarea.

---

## LEY 8: El Prompt Completo o Nada

Cuando le pasás un bloque a un agente, usás el botón "Copiar Prompt" que genera el contexto completo: system prompt del rol + instrucciones del bloque + changelog reciente + template de output. No le tires el bloque pelado porque pierde contexto y el resultado va a ser genérico.

---

## LEY 9: Iterar Rápido, Documentar Siempre

La velocidad importa, pero sin documentación la velocidad es caos. El ciclo es:

```
Visión → Bloques → Ejecutar → Output → Revisar → Siguiente
   ↑                                                    │
   └────────────────────────────────────────────────────┘
```

Cada vuelta del ciclo debe dejar registro. Si hiciste tres iteraciones sin actualizar el changelog, parás y documentás antes de seguir.

---

## LEY 10: El ZIP es el Backup Final

Al terminar una fase o un sprint, exportás el proyecto completo como ZIP. Ese ZIP tiene todo: PRD, arquitectura, bloques, outputs, changelog, readme. Si mañana se prende fuego la computadora, con ese ZIP reconstruís el proyecto desde cero.

---

*Estas leyes no son sugerencias. Son el framework que hace que el método funcione. Saltarse una ley hoy genera deuda de contexto que se paga mañana con horas perdidas.*
