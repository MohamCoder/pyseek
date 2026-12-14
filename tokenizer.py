import re

STOPWORDS = {
    "the", "is", "in", "and", "to", "of", "a", "for", "on",
    "with", "as", "by", "at", "an", "be", "this", "that", "it",
}


def tokenize(text):
    raw_tokens = re.findall(r"[a-z0-9]+", text.lower())
    return [tok for tok in raw_tokens if len(tok) > 1 and tok not in STOPWORDS]


def unique_terms(tokens):
    return set(tokens)
