from tokenizer import tokenize


def build_index(docs):
    inverted = {}
    term_freqs = {}
    for doc_id, text in docs.items():
        term_freqs[doc_id] = {}
        for word in tokenize(text):
            term_freqs[doc_id][word] = term_freqs[doc_id].get(word, 0) + 1
            inverted.setdefault(word, set()).add(doc_id)
    return {
        "inverted": inverted,
        "tf": term_freqs,
        "doc_count": len(docs),
    }


def boolean_lookup(index_data, parsed_query):
    inverted = index_data["inverted"]
    all_docs = set(index_data["tf"].keys())

    if parsed_query["include"]:
        hits = all_docs.copy()
        for word in parsed_query["include"]:
            hits &= inverted.get(word, set())
    elif parsed_query["optional"]:
        hits = set()
    else:
        hits = all_docs.copy()

    for word in parsed_query["optional"]:
        hits |= inverted.get(word, set())

    for word in parsed_query["exclude"]:
        hits -= inverted.get(word, set())

    return hits
