from deep_translator import GoogleTranslator
def translating(text: str):
    return GoogleTranslator(source='de', target='ru').translate(text)

