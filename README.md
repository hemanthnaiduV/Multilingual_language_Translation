# Multilingual_language_Translation

# 🗣️ Real-Time Speech-to-Speech Language Translator

A Python-based real-time language translator that captures spoken input, converts it into text, translates it into a target language, and speaks the translated text — all in real-time, without saving any temporary files.

---

## Features

- 🎤 Speech-to-Text using Google Speech Recognition  
- 🌍 Language Translation using Google Translate API  
- 🔊 Text-to-Speech in multiple languages using gTTS and pydub  
- 💡 Interactive: User selects the target language every time  
- ⚡ Efficient: Audio processed in-memory using `io.BytesIO`  
- 🧹 No temporary audio files are saved to disk  

---

## Supported Languages

| Option | Language                 | Language Code |
|--------|--------------------------|-------------|
| 1      | Telugu                   | te          |
| 2      | Hindi                    | hi          |
| 3      | French                   | fr          |
| 4      | Spanish                  | es          |
| 5      | German                   | de          |
| 6      | Chinese (Simplified)     | zh-cn       |
| 7      | Japanese                 | ja          |

---

# How It Works

1. Prompts the user to select the target language.
2. Listens to the user’s speech through the microphone.
3. Converts speech to text (English) using `SpeechRecognition`.
4. Translates the text into the target language using `googletrans`.
5. Uses `gTTS` and `pydub` to play the translated text in the target language.

---

# Requirements

Install the dependencies using:

pip install SpeechRecognition googletrans==4.0.0-rc1 gTTS pydub pyaudio

How to Run:
activate your conda environment and Navigate to the python file location and run the command:

python Speech_Translation_1.py
