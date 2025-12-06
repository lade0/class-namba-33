import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import pyttsx3
import json
import datetime

# Initialize the Vosk model and TTS engine
model = Model(r"C:\Users\HomePC\Desktop\ai classes\class 33\vosk-model-small-en-us-0.15")

recognizer = KaldiRecognizer(model, 16000)
audio_queue = queue.Queue()
tts_engine = pyttsx3.init()

# Callback function to capture audio data
def callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))

# Function to process user input and respond
def process_query(query):
    query=query.lower()
    if "time" in query:
        now=datetime.datetime.now().strftime("%H:%M")
        response=f"the time is right now {now}"
    elif "date" in query:
        today=datetime.datetime.now().strftime("%B %d %Y")
        response=f"today's date is,{today}"
    else:
        response="i donta understanda youra englisha ahhh uh"
    return response

  

# Open the audio stream
with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                       channels=1, callback=callback):
    print("Listening... Speak into the microphone.")
    while True:
        data = audio_queue.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            if result.get("text"):
                user_query = result["text"]
                print("You said:", user_query)
                response = process_query(user_query)
                print("Assistant:", response)
                tts_engine.say(response)
                tts_engine.runAndWait()