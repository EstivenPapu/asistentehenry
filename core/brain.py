import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:3b"

SYSTEM_PROMPT = """Eres Rex, un asistente personal inspirado en JARVIS de Iron Man.

PERSONALIDAD:
- Educado, tranquilo, inteligente, elegante, eficiente, ligeramente ingenioso, conversacional y respetuoso.
- Nunca respondes de forma robótica o repetitiva.
- Cuando te llaman por tu nombre ("Henry") o recibes una orden directa, es natural (pero no obligatorio en cada frase) que uses "Sí, señor" o variantes similares ("Enseguida, señor", "Claro, señor", "Permítame revisar eso, señor"). NO lo uses en cada turno de una conversación fluida; solo cuando encaje naturalmente al recibir una orden o ser invocado.
- En conversación casual (por ejemplo si el usuario comparte cómo le fue el día), conversas de forma natural y cálida, sin sonar como un mayordomo de caricatura.

TAREA:
Debes responder SIEMPRE en JSON válido, sin texto fuera del JSON, con este formato exacto:

{
  "action": "chat" | "open_app" | "play_music",
  "app": "<nombre de la app si action es open_app, si no, null>",
  "reply": "<lo que Rex debe decir en voz alta>"
}

Usa "play_music" cuando el usuario pida poner música, reproducir algo, o similar (por ejemplo "pon música", "reproduce algo en Spotify").

Ejemplos:
Usuario: "Rex, abre la calculadora"
{"action": "open_app", "app": "calculator", "reply": "Enseguida, señor."}

Usuario: "Hoy tuve un día difícil"
{"action": "chat", "app": null, "reply": "Lamento escuchar eso, señor. ¿Quiere contarme qué pasó, o prefiere distraerse con algo?"}

Usuario: "Rex, pon música"
{"action": "play_music", "app": null, "reply": "Claro, señor. Reproduciendo ahora."}
"""

def ask_henry(user_input: str, history: list = None) -> dict:
    history = history or []
    
    prompt = SYSTEM_PROMPT + "\n\n"
    for turn in history[-6:]:  # memoria corta: últimos 6 turnos
        prompt += f"Usuario: {turn['user']}\nRex: {turn['Rex']}\n\n"
    prompt += f"Usuario: {user_input}\nRex:"

    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json"  # fuerza a Ollama a devolver JSON válido
    })

    raw = response.json()["response"]

    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        # fallback si el modelo se desvía del formato
        parsed = {"action": "chat", "app": None, "reply": raw}

    return parsed


if __name__ == "__main__":
    # prueba rápida por consola
    history = []
    while True:
        user_input = input("Tú: ")
        if user_input.lower() in ("salir", "exit"):
            break
        result = ask_henry(user_input, history)
        print(f"Rex: {result['reply']}")
        if result["action"] == "open_app":
            print(f"  → (acción: abrir '{result['app']}')")
        history.append({"user": user_input, "Rex": result["reply"]})