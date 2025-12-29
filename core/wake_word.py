from config.settings import WAKE_WORDS

def wake_word_detected(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in WAKE_WORDS)
