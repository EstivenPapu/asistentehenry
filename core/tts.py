import io
import wave
from pathlib import Path
import sounddevice as sd
import soundfile as sf
from piper import PiperVoice, SynthesisConfig

VOICE_PATH = Path(__file__).resolve().parent / "es_ES-davefx-medium.onnx"

voice = PiperVoice.load(str(VOICE_PATH))

# Configuración de síntesis — aquí ajustamos el sonido de Henry
syn_config = SynthesisConfig(
    volume=0.2,          # 1.0 = normal, 0.5 = mitad de volumen, 1.5 = más fuerte
    length_scale=1.2,   # 1.0 = velocidad original; >1 = más lento, <1 = más rápido
    noise_scale=0.9,     # variación tonal; más bajo = más plano/uniforme, más alto = más "vivo" pero puede sonar inestable
    noise_w_scale=0.9,   # variación en el ritmo de las sílabas; similar idea al anterior
)

def speak(text: str):
    if not text:
        return

    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav_file:
        voice.synthesize_wav(text, wav_file, syn_config=syn_config)

    buffer.seek(0)
    data, samplerate = sf.read(buffer, dtype="float32")
    sd.play(data, samplerate)
    sd.wait()


if __name__ == "__main__":
    speak("Buenas tardes, señor. Henry está en línea y listo para ayudarle.")