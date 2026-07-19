import spacy

nlp = spacy.load("en_core_web_sm")


def preprocess_text(text: str) -> list[str]:
    doc = nlp(text.lower())

    tokens = [
        token.lemma_
        for token in doc
        if not token.is_stop
        and not token.is_punct
        and not token.is_space
        and token.is_alpha
    ]

    return tokens


if __name__ == "__main__":
    import sys
    sys.path.insert(0, ".")
    from src.extractor import extract_resume_text

    raw_text = extract_resume_text(sys.argv[1])
    tokens = preprocess_text(raw_text)
    print("Token count:", len(tokens))
    print(tokens)