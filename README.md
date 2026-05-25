# Gestor de tareas

Aplicación web sencilla para gestionar tareas, desarrollada con [Flask](https://flask.palletsprojects.com/). Las tareas se guardan en un archivo JSON local (`tareas.json`).

## Requisitos

- Python 3.10 o superior
- pip

## Instalación

1. Clona el repositorio:

   ```bash
   git clone https://github.com/Adonai24/gestor_tareas.git
   cd gestor_tareas
   ```

2. Crea y activa un entorno virtual:

   **Windows (PowerShell):**

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

## Ejecución

Con el entorno virtual activado:

```bash
python app.py
```

Abre el navegador en [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Uso

- Escribe una tarea en el formulario y envíala para añadirla.
- Marca una tarea como completada desde la lista.
- Las tareas pendientes aparecen antes que las completadas.

## Estructura del proyecto

```
gestor_tareas/
├── app.py              # Servidor Flask y lógica de tareas
├── templates/
│   └── index.html      # Interfaz web
├── tareas.json         # Datos persistidos (se crea/actualiza al usar la app)
├── requirements.txt
└── .gitignore
```

## Licencia

Proyecto personal de uso libre.
