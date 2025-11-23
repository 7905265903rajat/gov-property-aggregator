def clean_text(text: str):
    if text:
        return text.replace(\"\\n\", \"\").replace(\"\\t\", \"\").strip()
    return text
