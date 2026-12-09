# Mis cursos del Google Developer Program

Tablero central de mi avance. Cada curso tiene **su propio repositorio** con bitácora, notas y código; este repo los **sincroniza** y los resume.

## Tablero

<!-- TABLERO:INICIO -->
_Sincronizado: 2026-12-09 16:56 UTC_

| Curso | Repo | Avance | Estado | Última actualización |
|---|---|---|---|---|
| Primeros pasos con Google AI Studio y la API de Gemini con Node.js | [curso-gemini-api-nodejs](https://github.com/REKOL08/curso-gemini-api-nodejs) | 0% | ⬜ no_iniciado | 2026-12-09 |
| ADK: de los conceptos básicos a agentes multiherramienta (y multimodales) | [curso-adk-agentes](https://github.com/REKOL08/curso-adk-agentes) | 0% | ⬜ no_iniciado | 2026-12-09 |
| Ciencia de datos asistida por IA con BigQuery y Gemini | [curso-bigquery-gemini](https://github.com/REKOL08/curso-bigquery-gemini) | 0% | ⬜ no_iniciado | 2026-12-09 |
<!-- TABLERO:FIN -->

## Cómo funciona la sincronización

1. Cada repo de curso guarda su estado en `progress.json` y se actualiza con `scripts/actualizar.py`.
2. `scripts/sync.py` lee los `progress.json` de los repos públicos y regenera este tablero y `estado.json`.
3. El workflow `.github/workflows/sync.yml` lo ejecuta cada día y a demanda (pestaña *Actions → Run workflow*). No usa secretos.
4. Los agentes de `.claude/agents/` (Claude Code) se encargan de documentar cada curso y de lanzar la sincronización. Ver `docs/PROTOCOLO.md`.

## Agregar un curso nuevo

1. Crea un repo `curso-...` con la misma estructura (copia de uno existente).
2. Añádelo a `cursos.json`.
3. Ejecuta `python scripts/sync.py` (o el workflow).

Perfil de origen: <https://me.developers.google.com/learning>
