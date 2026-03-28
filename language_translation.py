from tkinter import *
from deep_translator import GoogleTranslator
import pyperclip
import pyttsx3
from gtts import gTTS
import pygame
import os

# Language dictionary
lang_dict = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese (Simplified)": "zh-CN",
    "Turkish": "tr",
    "Urdu": "ur"
}

# Create the main window
root = Tk()
root.title("Language Translation Tool")

# Text entry
text_label = Label(root, text="Enter text to translate:")
text_label.pack(pady=5)

text_entry = Entry(root, width=50)
text_entry.pack(pady=5)

# Source language selection
source_label = Label(root, text="Source Language:")
source_label.pack(pady=5)

source_var = StringVar()
source_var.set("English")  # default to English
source_menu = OptionMenu(root, source_var, *list(lang_dict.keys()))
source_menu.pack(pady=5)

# Target language selection
target_label = Label(root, text="Target Language:")
target_label.pack(pady=5)

target_var = StringVar()
target_var.set("Spanish")  # default to Spanish
target_menu = OptionMenu(root, target_var, *list(lang_dict.keys()))
target_menu.pack(pady=5)

# Translate button
def translate():
    text = text_entry.get()
    source = lang_dict[source_var.get()]
    target = lang_dict[target_var.get()]
    if text:
        try:
            translator = GoogleTranslator(source=source, target=target)
            translated = translator.translate(text)
            result_label.config(text=translated)
        except Exception as e:
            result_label.config(text=f"Error: {str(e)}")

translate_button = Button(root, text="Translate", command=translate)
translate_button.pack(pady=10)

# Result display
result_label = Label(root, text="", wraplength=400, justify=LEFT)
result_label.pack(pady=5)

# Copy button
def copy_text():
    translated = result_label.cget("text")
    if translated and not translated.startswith("Error"):
        pyperclip.copy(translated)

copy_button = Button(root, text="Copy Translated Text", command=copy_text)
copy_button.pack(pady=5)

# Text-to-speech button
def speak_text():
    translated = result_label.cget("text")
    if translated and not translated.startswith("Error"):
        target_lang = lang_dict[target_var.get()]
        try:
            # Try Google TTS first (better for non-Latin languages)
            tts = gTTS(text=translated, lang=target_lang, slow=False)
            tts.save("temp.mp3")
            pygame.mixer.init()
            pygame.mixer.music.load("temp.mp3")
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.wait(100)
            pygame.mixer.quit()
            os.remove("temp.mp3")
        except Exception as e:
            # Fallback to pyttsx3 if gTTS fails
            try:
                engine = pyttsx3.init()
                engine.setProperty('rate', 120)
                engine.say(translated)
                engine.runAndWait()
            except:
                pass  # Silent fail if both fail

speak_button = Button(root, text="Speak Translated Text", command=speak_text)
speak_button.pack(pady=5)

# Start the GUI event loop
root.mainloop()