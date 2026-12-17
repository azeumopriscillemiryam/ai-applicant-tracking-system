
import re
import unicodedata


def normalize_text(text):

    text = unicodedata.normalize("NFKD", text)

    text = "".join(
        char for char in text
        if not unicodedata.combining(char)
    )

    text = text.casefold()

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def clean_text(text):

    text = normalize_text(text)

    # Remove email addresses and URLs
    text = re.sub(
        r"\S+@\S+",
        " ",
        text
    )

    text = re.sub(
        r"https?://\S+",
        " ",
        text
    )

    # Keep relevant technical symbols
    text = re.sub(
        r"[^\w\s+#]",
        " ",
        text
    )

    text = re.sub(r"\s+", " ", text)

    return text.strip()


if __name__ == "__main__":

    sample = (
        "Experienced Data Scientist! "
        "Skills: Python, SQL, Power BI."
    )

    print("Original text:", sample)
    print("Cleaned text:", clean_text(sample))
