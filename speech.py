
# ==========================================
# MERA - SPEECH
# ==========================================

import sys
import pyttsx3
import pyaudiowpatch

# Make PyAudioWPatch available as pyaudio
# for SpeechRecognition
sys.modules["pyaudio"] = pyaudiowpatch

import speech_recognition as sr

from config import (
    SAMPLE_RATE,
    LISTEN_TIMEOUT,
    PHRASE_TIME_LIMIT,
    SPEECH_RATE,
    SPEECH_VOLUME
)


# ==========================================
# SPEECH RECOGNITION
# ==========================================

recognizer = sr.Recognizer()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8


# ==========================================
# TEXT TO SPEECH
# FEMALE VOICE - MICROSOFT ZIRA
# ==========================================

def speak(text):

    text = str(text)

    print(f"MERA: {text}")

    try:

        # Initialize Windows SAPI5
        engine = pyttsx3.init("sapi5")

        # Get installed voices
        voices = engine.getProperty("voices")

        # --------------------------------------
        # Select Microsoft Zira
        # --------------------------------------

        zira_voice = None

        for voice in voices:

            voice_name = voice.name.lower()

            if "zira" in voice_name:

                zira_voice = voice.id
                break


        # --------------------------------------
        # Set Zira voice
        # --------------------------------------

        if zira_voice:

            engine.setProperty(
                "voice",
                zira_voice
            )

        else:

            print("Microsoft Zira voice not found.")
            print("Using default Windows voice.")


        # --------------------------------------
        # Voice settings
        # --------------------------------------

        engine.setProperty(
            "rate",
            SPEECH_RATE
        )

        engine.setProperty(
            "volume",
            SPEECH_VOLUME
        )


        # --------------------------------------
        # Speak
        # --------------------------------------

        engine.say(text)

        engine.runAndWait()

        engine.stop()

        del engine


    except Exception as e:

        print("TTS Error:", e)


# ==========================================
# LISTEN
# ==========================================

def listen():

    try:

        with sr.Microphone(
            sample_rate=SAMPLE_RATE
        ) as source:

            print("\n🎤 Listening...")


            # ----------------------------------
            # Adjust for background noise
            # ----------------------------------

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )


            # ----------------------------------
            # Listen
            # ----------------------------------

            try:

                audio = recognizer.listen(
                    source,
                    timeout=LISTEN_TIMEOUT,
                    phrase_time_limit=PHRASE_TIME_LIMIT
                )

            except sr.WaitTimeoutError:

                print("No speech detected.")

                return ""


    except Exception as e:

        print("Microphone Error:", e)

        return ""


    # ==========================================
    # SPEECH → TEXT
    # ==========================================

    try:

        print("🧠 Recognizing...")


        text = recognizer.recognize_google(
            audio
        )


        print(f"You: {text}")


        return text.lower()


    except sr.UnknownValueError:

        print(
            "❌ I couldn't understand you."
        )

        return ""


    except sr.RequestError as e:

        print(
            "❌ Speech recognition service error:",
            e
        )

        return ""

