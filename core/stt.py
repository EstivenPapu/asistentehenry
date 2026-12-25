import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel

RATE = 16000
DURATION = 4  # segundos que graba después de la wake word

# "base" es un buen balance velocidad/precisión para CPU en español
model = WhisperModel("base", device="cpu", compute_type="int8")

def record_audio(duration=DURATION, samplerate=RATE):
    print(f"Grabando ({duration}s)... habla ahora.")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype="int16")
    sd.wait()
    return audio.flatten()

def transcribe(audio_data, samplerate=RATE):
    # faster-whisper espera float32 normalizado entre -1 y 1
    audio_float = audio_data.astype(np.float32) / 32768.0

    segments, info = model.transcribe(audio_float, language="es")
    text = " ".join(segment.text for segment in segments).strip()
    return text


if __name__ == "__main__":
    audio = record_audio()
    print("Transcribiendo...")
    result = transcribe(audio)
    print(f"Dijiste: {result}")