---
name: agent-discovery
description: "Discover and map external AI agents (Roo, Continue, Windsurf, etc.) based on local configuration folders. This skill enables the TORO Cockpit to integrate with a wide range of coding assistants."
user-invocable: true
risk: safe
---

# Agent Discovery Skill

This skill provides instructions and patterns for identifying external AI agents installed on the user's system to integrate them into the TORO Cockpit orchestration workflow.

## 🛠️ Supported Agents & Detection Patterns

The following patterns can be used to detect installed agents in the user's HOME directory (`C:\Users\mauri`):

| Agent | Detection Path | Description |
| :--- | :--- | :--- |
| **Roo-Cline** | `.roo/` or `.cline/` | High-autonomy coding agent. |
| **Continue** | `.continue/` | Popular IDE extension for chat and autocomplete. |
| **Windsurf** | `.windsurf/` or `.codeium/` | Codeium's specialized AI IDE. |
| **Goose** | `.goose/` | Block/Salesforce open-source agent. |
| **OpenHands** | `.openhands/` | Formerly OpenDevin, complex task solver. |
| **Trae** | `.trae/` | ByteDance's adaptive AI IDE. |
| **Cursor** | `.cursor/` | AI-first code editor. |
| **Factory** | `.factory/` | AI agentic workflows platform. |

## 🚀 Orchestration Integration

When an agent is detected:
1. **Register in Store**: Add the agent to the `store` with a unique ID and `source: 'external'`.
2. **Icon Mapping**: Assign the appropriate brand color and icon (e.g., Roo uses `#f472b6`, Windsurf uses `#60a5fa`).
3. **Usage**: Allow blocks in the **Pipeline Visual (BN-004)** to be assigned to these agents.

## 📝 Implementation Notes

- **Read-Only**: This skill primarily focuses on detection. It does NOT modify external agent configs.
- **Privacy**: Only metadata (existence, version if possible) should be stored in the TORO Cockpit.
