import re


class TextProcessor:

    @staticmethod
    def normalize_text(text: str) -> str:

        # Join URLs broken after a hyphen
        text = re.sub(r"-\s*\n\s*", "-", text)

        # Collapse multiple spaces
        text = re.sub(r"[ \t]+", " ", text)

        return text