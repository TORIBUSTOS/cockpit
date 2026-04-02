# PRD: Avatar Forge – Generador de Avatares + Lore

## 🎯 Objetivo
Crear una herramienta de generación rápida de identidades (visual + narrativa) para personajes y agentes del ecosistema TORO/HASTUR.

## 🚀 Alcance (MVP)
- **Visual**: Generación de imagen cuadrada (avatar) mediante prompts optimizados.
- **Lore**: Generación de bio corta, habilidades (stats) y tags de personalidad.
- **Componente**: `AvatarCard` reactivo que renderiza la identidad con estética premium HASTUR.
- **Exportación**: Botón para copiar el JSON de identidad o descargar la tarjeta como imagen.

## 🏗️ Arquitectura de Datos
```typescript
interface AvatarIdentity {
  id: string;
  name: string;
  role: string;
  image: string; // URL base64 o path
  lore: string;  // Bio de max 280 caracteres
  stats: {
    power: number;
    speed: number;
    intelligence: number;
    chaos: number;
  };
  tags: string[]; // ['aggregator', 'stealth', 'logic']
}
```

## 🛠️ Stack Tecnológico
- **UI**: Framer Motion, Lucide Icons.
- **AI Core**: 
  - Texto: Gemini 1.5 Pro (Generación de Lore).
  - Imagen: DALL-E 3 / Stable Diffusion (vía API).

## 🎨 Guía de Estilo
- **Bordes**: Glassmorphism con bordes dorados (tokens HASTUR).
- **Tipografía**: Montserrat (Bold para nombres).
- **Efectos**: Hover con brillo dinámico (glow).

---
*Documento generado por Rosario (Arquitecto HASTUR)*
