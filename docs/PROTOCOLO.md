# Protocolo de registro

## Reglas de honestidad
- El avance refleja **solo lo que la persona hizo y confirmó** (o hay evidencia en el repo). Los agentes no completan videos, cuestionarios ni laboratorios en su nombre.
- `completado` exige nota o evidencia (captura, código ejecutado, insignia). Sin eso: `en_curso`.
- No se publican claves, tokens, `.env`, IDs privados ni datos sensibles.

## Flujo de un agente de curso
1. Clonar el repo del curso y leer `progress.json`, `BITACORA.md` y `CLAUDE.md`.
2. Registrar el avance con `python scripts/actualizar.py <id> <estado> "nota" "evidencia"`.
3. Añadir notas en `notas/` y código en su carpeta.
4. Commit en español, descriptivo, y push.
5. Avisar al sincronizador (o esperar al workflow diario).

## Flujo del sincronizador
1. Ejecutar `python scripts/sync.py`.
2. Revisar `estado.json`: cursos `sin_datos` o porcentajes que no coincidan con la bitácora.
3. Commit del tablero y push; informar inconsistencias a la persona.
