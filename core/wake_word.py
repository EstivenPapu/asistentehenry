import sounddevice as sd
import numpy as np
from openwakeword.model import Model

# Carga el modelo preentrenado genérico (se descarga solo la primera vez)
model = Model(wakeword_models=["hey_jarvis"], inference_framework="onnx")

CHUNK = 1280  # tamaño de frame que espera openWakeWord
RATE = 16000

def listen_for_wake_word():
    print("Escuchando... di 'hey jarvis' para probar.")

    def callback(indata, frames, time, status):
        if status:
            print(status)

        audio_data = indata[:, 0].astype(np.int16)
        prediction = model.predict(audio_data)

        for wakeword, score in prediction.items():
            if score > 0.5:  # umbral de confianza
                print(f"¡Wake word detectada! ({wakeword}, score={score:.2f})")

    with sd.InputStream(
        samplerate=RATE,
        channels=1,
        dtype="int16",
        blocksize=CHUNK,
        callback=callback
    ):
        try:
            while True:
                sd.sleep(1000)
        except KeyboardInterrupt:
            print("\nDeteniendo...")


if __name__ == "__main__":
    listen_for_wake_word()