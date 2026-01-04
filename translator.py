from deep_translator import GoogleTranslator # type: ignore

print("=== Translator ===")

text = input("Enter text you would like to translate: ")
target_lang = input("Target language (e.g. en, zh-CN, ms): ")

translated = GoogleTranslator(
    source='auto',
    target=target_lang
).translate(text)

print("\nTranslated Text:")
print(translated)