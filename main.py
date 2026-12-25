import threading
import numpy as np
import sounddevice as sd
from openwakeword.model import Model
from PyQt6.QtWidgets import QApplication

from core.stt import record_audio, transcribe
from core.brain import ask_henry
from core.tts import speak
from core.state import state_signal
from tools.computer_tool import open_app
from tools.spotify_tool import play_music
from ui.main_window import HenryUI

ww_model = Model(wakeword_models=["hey_jarvis"], inference_framework="onnx")
CHUNK = 1280
RATE = 16000

history = []

def handle_command():
    state_signal.changed.emit("LISTENING")
    audio = record_audio()

    state_signal.changed.emit("THINKING")
    text = transcribe(audio)

    if not text:
        state_signal.changed.emit("IDLE")
        return

    print(f"Tú dijiste: {text}")
    result = ask_henry(text, history)
    print(f"Rex: {result['reply']}")

    state_signal.changed.emit("SPEAKING")
    speak(result["reply"])

    if result["action"] == "open_app":
        state_signal.changed.emit("EXECUTING")
        open_app(result["app"])
    elif result["action"] == "play_music":
        state_signal.changed.emit("EXECUTING")
        play_music()

    history.append({"user": text, "Rex": result["reply"]})
    state_signal.changed.emit("IDLE")


def henry_loop():
    wake_detected = threading.Event()

    def callback(indata, frames, time, status):
        audio_data = indata[:, 0].astype(np.int16)
        prediction = ww_model.predict(audio_data)
        for wakeword, score in prediction.items():
            if score > 0.5:
                wake_detected.set()

    while True:
        state_signal.changed.emit("IDLE")
        wake_detected.clear()

        with sd.InputStream(
            samplerate=RATE, channels=1, dtype="int16",
            blocksize=CHUNK, callback=callback
        ):
            while not wake_detected.is_set():
                sd.sleep(100)

        handle_command()
        ww_model.reset()


if __name__ == "__main__":
    app = QApplication([])
    window = HenryUI()
    state_signal.changed.connect(window.set_state)
    window.show()

    threading.Thread(target=henry_loop, daemon=True).start()

    app.exec()