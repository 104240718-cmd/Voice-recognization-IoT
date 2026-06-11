import json
import queue
from vosk import Model, KaldiRecognizer
import sounddevice as sd



# =========================
# IoT Simulation
# =========================

class SimulatedIoT:

    def __init__(self):
        self.light = False
        self.fan = False
        self.door = False

    def light_on(self):
        self.light = True
        print("💡 Light ON")

    def light_off(self):
        self.light = False
        print("💡 Light OFF")

    def fan_on(self):
        self.fan = True
        print("🌀 Fan ON")

    def fan_off(self):
        self.fan = False
        print("🌀 Fan OFF")

    def open_door(self):
        self.door = True
        print("🚪 Door OPENED")

    def close_door(self):
        self.door = False
        print("🚪 Door CLOSED")

    def status(self):
        print("\n========== STATUS ==========")
        print("Light:", "ON" if self.light else "OFF")
        print("Fan  :", "ON" if self.fan else "OFF")
        print("Door :", "OPEN" if self.door else "CLOSED")
        print("============================\n")


iot = SimulatedIoT()


# =========================
# Command Handler
# =========================

def handle_command(text):

    text = text.lower()

    print(f"\n🗣️ Recognized: {text}")

    if "light" in text:

        if "on" in text:
            iot.light_on()
            return

        if "off" in text:
            iot.light_off()
            return

    if "fan" in text:

        if "on" in text:
            iot.fan_on()
            return

        if "off" in text:
            iot.fan_off()
            return

    if "door" in text:

        if "open" in text:
            iot.open_door()
            return

        if "close" in text:
            iot.close_door()
            return

    if "status" in text:
        iot.status()
        return

    print("❓ Command not recognized")


# =========================
# Voice Recognition
# =========================

import os

MODEL_PATH = "vosk-model-small-en-us-0.15"
print("Current directory:", os.getcwd())
print("Model path:", os.path.abspath(MODEL_PATH))
print("Model exists:", os.path.exists(MODEL_PATH))

if os.path.exists(MODEL_PATH):
    print("Contents:")
    print(os.listdir(MODEL_PATH))

print("Loading Vosk model...")

model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, 16000)

audio_queue = queue.Queue()


def callback(indata, frames, time_info, status):

    audio_queue.put(bytes(indata))


print("===================================")
print("VOICE CONTROL READY")
print("Say:")
print("- turn on the light")
print("- turn off the light")
print("- turn on the fan")
print("- turn off the fan")
print("- open the door")
print("- close the door")
print("- status")
print("Press Ctrl + C to stop")
print("===================================")

try:

    with sd.InputStream(
        samplerate=16000,
        blocksize=8000,
        dtype='int16',
        channels=1,
        callback=callback
    ):

        while True:

            data = audio_queue.get()

            if recognizer.AcceptWaveform(data):

                result = json.loads(
                    recognizer.Result()
                )

                text = result.get(
                    "text",
                    ""

                    
                ).strip()

                if text:
                    handle_command(text)

except KeyboardInterrupt:
    print("\nProgram stopped.")