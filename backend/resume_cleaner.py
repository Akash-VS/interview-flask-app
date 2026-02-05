import re

def clean_text(text):
    # Convert to lowercase
    text = text.lower()

    # Remove unwanted symbols (keep letters, numbers, basic punctuation)
    text = re.sub(r"[^a-z0-9.,\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()

