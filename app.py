import json
from pathlib import Path

from flask import Flask, request, redirect, render_template

app = Flask(__name__)

ARCHIVO_TAREAS = Path(__file__).parent / "tareas.json"

tareas: list[dict] = []
_siguiente_id = 1


def cargar_tareas() -> None:
    global tareas, _siguiente_id
    if not ARCHIVO_TAREAS.exists():
        return
    with ARCHIVO_TAREAS.open(encoding="utf-8") as f:
        data = json.load(f)
    tareas = data.get("tareas", [])
    _siguiente_id = data.get("siguiente_id", 1)
    if tareas:
        max_id = max(t["id"] for t in tareas)
        if _siguiente_id <= max_id:
            _siguiente_id = max_id + 1


def guardar_tareas() -> None:
    data = {"tareas": tareas, "siguiente_id": _siguiente_id}
    with ARCHIVO_TAREAS.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def agregar_tarea(texto: str) -> dict:
    global _siguiente_id
    tarea = {"id": _siguiente_id, "texto": texto, "hecho": False}
    tareas.append(tarea)
    _siguiente_id += 1
    guardar_tareas()
    return tarea


def completar_tarea(id: int) -> bool:
    for tarea in tareas:
        if tarea["id"] == id:
            tarea["hecho"] = True
            guardar_tareas()
            return True
    return False


cargar_tareas()


@app.route("/")
def index():
    tareas_ordenadas = sorted(tareas, key=lambda t: t["hecho"])
    return render_template("index.html", tareas=tareas_ordenadas)


@app.route("/agregar", methods=["POST"])
def agregar():
    texto_tarea = request.form.get("texto_tarea")
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect("/")


@app.route("/completar/<int:id>")
def completar(id):
    completar_tarea(id)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
