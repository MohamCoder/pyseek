import json
import os


def save_index(index_data, cache_path="index_cache.json"):
    serialized_inverted = {
        word: sorted(doc_ids) for word, doc_ids in index_data["inverted"].items()
    }
    payload = {
        "inverted": serialized_inverted,
        "tf": index_data["tf"],
        "doc_count": index_data["doc_count"],
    }
    with open(cache_path, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)


def load_index(cache_path="index_cache.json"):
    if not os.path.exists(cache_path):
        return None
    with open(cache_path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    data["inverted"] = {
        word: set(doc_ids) for word, doc_ids in data["inverted"].items()
    }
    return data
