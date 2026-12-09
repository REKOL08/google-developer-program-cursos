#!/usr/bin/env python3
"""Sincroniza el tablero central leyendo progress.json de cada repo de curso.

Solo usa la biblioteca estándar. Lee los repos públicos por HTTPS (sin tokens),
actualiza el bloque de PROGRESO en README.md y escribe estado.json.
"""
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
INICIO, FIN = "<!-- TABLERO:INICIO -->", "<!-- TABLERO:FIN -->"
ICONO = {"no_iniciado": "⬜", "en_curso": "🟡", "completado": "✅", "sin_datos": "❓"}


def descargar(repo, rama="main"):
    url = f"https://raw.githubusercontent.com/{repo}/{rama}/progress.json"
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception as e:  # red, 404, JSON inválido
        return {"error": f"{type(e).__name__}: {e}"}


def main():
    cursos = json.loads((RAIZ / "cursos.json").read_text(encoding="utf-8"))["cursos"]
    resumen, filas = [], [
        "| Curso | Repo | Avance | Estado | Última actualización |",
        "|---|---|---|---|---|",
    ]
    for c in cursos:
        d = descargar(c["repo"])
        if "error" in d:
            estado, pct, fecha = "sin_datos", None, "—"
        else:
            estado, pct, fecha = d["estado"], d["porcentaje"], d.get("actualizado", "—")
        resumen.append({"id": c["id"], "repo": c["repo"], "estado": estado, "porcentaje": pct, "actualizado": fecha})
        enlace = f"[{c['repo'].split('/')[1]}](https://github.com/{c['repo']})"
        pct_txt = f"{pct}%" if pct is not None else "—"
        filas.append(f"| {c['titulo']} | {enlace} | {pct_txt} | {ICONO[estado]} {estado} | {fecha} |")

    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    bloque = f"{INICIO}\n_Sincronizado: {ahora}_\n\n" + "\n".join(filas) + f"\n{FIN}"
    readme = RAIZ / "README.md"
    texto = readme.read_text(encoding="utf-8")
    texto = texto.split(INICIO)[0] + bloque + texto.split(FIN)[1]
    readme.write_text(texto, encoding="utf-8")
    (RAIZ / "estado.json").write_text(
        json.dumps({"sincronizado": ahora, "cursos": resumen}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("Sincronizado:", ", ".join(f"{r['id']}={r['estado']}" for r in resumen))


if __name__ == "__main__":
    main()
