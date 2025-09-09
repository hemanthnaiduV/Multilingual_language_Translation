import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import os
import uuid
import time  # for delay to allow audio to play

recognizer = sr.Recognizer()
translator = Translator()

language_options = {
    "1": ("Telugu", "te"),
    "2": ("Hindi", "hi"),
    "3": ("French", "fr"),
    "4": ("Spanish", "es"),
    "5": ("German", "de"),
    "6": ("Chinese (Simplified)", "zh-cn"),
    "7": ("Japanese", "ja"),
}

def listen():
    with sr.Microphone() as source:
        print("\nListening... 🎤 (Say 'exit' to quit)")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            text = recognizer.recognize_google(audio)
            print("You said:", text)
            return text
        except sr.UnknownValueError:
            print("Sorry, could not understand audio.")
            return ""
        except sr.RequestError:
            print("Check your internet connection.")
            return ""

def select_language():
    print("\nSelect target language to translate into:")
    for key, (name, code) in language_options.items():
        print(f"{key}. {name}")

    choice = input("\nEnter option number (e.g., 1 for Telugu): ").strip()
    return language_options.get(choice, ("Hindi", "hi"))[1]

def speak(text, lang_code):
    """Save mp3 and play using system command on Windows"""
    temp_filename = f"temp_audio_{uuid.uuid4().hex}.mp3"
    tts = gTTS(text=text, lang=lang_code)
    tts.save(temp_filename)

    # Play using Windows default player
    os.system(f'start /min "" "{temp_filename}"')

    # Wait enough time for the audio to play before deleting
    time.sleep(5)

    os.remove(temp_filename)

if __name__ == "__main__":
    while True:
        target_lang = select_language()
        command = listen()

        if command.lower() == "exit":
            print("Exiting...")
            speak("Goodbye!", target_lang)
            break
        elif command != "":
            translated = translator.translate(command, dest=target_lang)
            print(f"Translated ({target_lang}): {translated.text}")
            speak(translated.text, target_lang)
