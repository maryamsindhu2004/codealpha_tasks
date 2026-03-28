# Language Translation Tool

A simple Python GUI application for translating text between languages using Google Translate API via the deep-translator library.

## Features

- Enter text to translate
- Select source and target languages from a dropdown
- Translate button to get the translated text
- Display the translated text
- Copy the translated text to clipboard
- Text-to-speech feature to speak the translated text

## Requirements

- Python 3.x
- Tkinter (usually included with Python)
- deep-translator
- pyperclip
- pyttsx3

## Installation

1. Clone or download the project.
2. Create a virtual environment: `python -m venv .venv`
3. Activate the virtual environment: `.venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the application: `python main.py`

1. Enter the text you want to translate in the text box.
2. Select the source language.
3. Select the target language.
4. Click "Translate".
5. The translated text will appear below.
6. Click "Copy Translated Text" to copy to clipboard.
7. Click "Speak Translated Text" to hear it.

## Supported Languages

- English
- Spanish
- French
- German
- Italian
- Portuguese
- Russian
- Japanese
- Korean
- Chinese (Simplified)
- Turkish
- Urdu

## Troubleshooting

- If translation fails, check your internet connection.
- For TTS issues, the app uses Google Text-to-Speech (gTTS) for better language support, with pyttsx3 as fallback. It should work for all supported languages including Urdu. Ensure you have an internet connection for gTTS and speakers/audio enabled.
- If GUI doesn't open, make sure Tkinter is available (it's included in most Python installations).