from deep_translator import GoogleTranslator

def translate_text():
    text = input("Enter text to translate: ")
    translated = GoogleTranslator(source='auto', target='bn').translate(text)
    print("\nTranslated text:", translated)

if __name__ == "__main__":
    translate_text()


