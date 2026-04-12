import speech_recognition as sr
from googletrans import Translator
import pyttsx3

# Initialize recognizer, translator, and speaker
recognizer = sr.Recognizer()
translator = Translator()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def get_audio():
    with sr.Microphone() as source:
        print("🎤 Speak now...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        print("❌ Could not understand audio")
        return None
    except sr.RequestError:
        print("❌ Speech service error")
        return None

def translate_text(text, target_lang):
    try:
        translated = translator.translate(text, dest=target_lang)
        print("Translated:", translated.text)
        return translated.text
    except Exception as e:
        print("❌ Translation error:", e)
        return None

def main():
    print("🌍 Voice Translator Started")

    while True:
        print("\nChoose language to translate to:")
        print("1. French (fr)")
        print("2. Spanish (es)")
        print("3. German (de)")
        print("4. Yoruba (yo)")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "5":
            print("👋 Exiting...")
            break

        lang_dict = {
            "1": "fr",
            "2": "es",
            "3": "de",
            "4": "yo"
        }

        if choice not in lang_dict:
            print("❌ Invalid choice")
            continue

        target_lang = lang_dict[choice]

        # Step 1: Speech to text
        spoken_text = get_audio()

        if spoken_text:
            # Step 2: Translate
            translated_text = translate_text(spoken_text, target_lang)

            if translated_text:
                # Step 3: Speak translated text
                speak(translated_text)

if __name__ == "__main__":
    main()