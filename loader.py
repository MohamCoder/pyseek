import os


def load_documents(folder_path):
    docs = {}
    seen_paths = set()
    for root, _, files in os.walk(folder_path):
        for filename in sorted(files):
            if not filename.endswith((".txt", ".md")):
                continue
            full_path = os.path.realpath(os.path.join(root, filename))
            if full_path in seen_paths:
                continue
            seen_paths.add(full_path)
            doc_id = os.path.relpath(full_path, folder_path)
            with open(full_path, "r", encoding="utf-8") as handle:
                docs[doc_id] = handle.read()
    return docs
