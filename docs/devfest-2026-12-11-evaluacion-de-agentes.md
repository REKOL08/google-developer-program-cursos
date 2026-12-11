# DevFest virtual (cierre de temporada 2026): evaluación de agentes de IA

Fecha: 11 de diciembre de 2026 · Presentan: Annie Wang y Rachel Myers

## Pendiente (hacerlo yo)

- [ ] Canjear los créditos con una **cuenta personal** de Google (la cuenta no personal da el error CRED-101): https://goo.gle/devfest2026
- [ ] En esa página: crear el proyecto de Google Cloud del evento
- [ ] Abrir Cloud Shell con la misma cuenta y correr el laboratorio
- [ ] Enviar un regalo a Ribbon Village
- [ ] Al terminar, limpiar para que no siga corriendo (ver abajo)

## Enlaces

- Laboratorio (hay versión en español): https://goo.gle/devfest2026lab
- Código: https://github.com/gca-americas/agent-eval-workshop
- Árbol 3D: https://ribbon-village-680476413759.us-central1.run.app/e/devfest/tree

## Comandos (en Cloud Shell)

```bash
cd ~
git clone https://github.com/gca-americas/agent-eval-workshop
cd ~/agent-eval-workshop
./setup_project.sh
./setup_codelab.sh
```

El banco de trabajo queda en el puerto 4700. Código de evento por defecto: devfest.

Limpieza:

```bash
scripts/stop.sh
gcloud run services delete giftstudio --region us-central1 --quiet
```

## Ideas clave

1. Calificar las acciones y el camino del agente, no la prosa de la respuesta.
2. Primero jueces de código (gratis y consistentes); el juez LLM solo para lo que exige leer.
3. Al juez LLM: preguntas de sí/no, y repetirlas.
4. Corregir una cosa por ciclo; revisar qué puede ver y hacer el agente antes de tocar la instrucción.
5. Guardar un conjunto de datos sellado para la verificación final.
6. pass@k = puede hacerlo; pass^k = se puede contar con ello.

## Sesiones del laboratorio

| # | Sesión | Qué se hace |
|---|--------|-------------|
| 1 | La historia | 8 regalos con el agente del día uno (0/8) |
| 2 | Construir | Agente ADK con herramientas y un flujo de 4 nodos |
| 3 | Seis dimensiones | Herramientas, fundamentación, trayectoria, multiturno, transferencia, extremo a extremo |
| 4 | Jueces | Juez de código, rúbrica LLM, confiabilidad |
| 5 | Mejora gradual | 3 correcciones, una por ciclo (0 a 8 de 8) |
| 6 | Autorreparación | Puerta de lanzamiento y bucle que corrige el agente |
