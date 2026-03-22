import queue
import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

model = Model("models/vosk")
recognizer = KaldiRecognizer(model, 16000)

def listen():
    with sd.RawInputStream(samplerate=16000, blocksize=8000,
                           dtype='int16', channels=1, callback=callback):

        print("🎤 Listening...")

        while True:
            data = q.get()

            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")

                if text:
                    return text