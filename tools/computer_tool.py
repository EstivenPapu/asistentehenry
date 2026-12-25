import os

# Mapa de apps conocidas. "spotify" usa el protocolo URI que Windows
# registra automáticamente al instalar la app de escritorio.
APP_PATHS = {
    "calculator": "calc.exe",
    "calculadora": "calc.exe",
    "notepad": "notepad.exe",
    "bloc de notas": "notepad.exe",
    "spotify": "spotify:",
}

def open_app(app_name: str) -> bool:
    app_name = app_name.lower().strip()
    path = APP_PATHS.get(app_name)

    if not path:
        print(f"No sé cómo abrir '{app_name}' todavía.")
        return False

    try:
        os.startfile(path)
        return True
    except Exception as e:
        print(f"Error abriendo {app_name}: {e}")
        return False