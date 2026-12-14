from tokenizer import tokenize


def parse_query(raw_query):
    parsed = {
        "include": set(),
        "optional": set(),
        "exclude": set(),
    }
    mode = "include"
    for part in raw_query.split():
        if part == "AND":
            mode = "include"
        elif part == "OR":
            mode = "optional"
        elif part == "NOT":
            mode = "exclude"
        else:
            parsed[mode].update(tokenize(part))
            mode = "include"
    return parsed
