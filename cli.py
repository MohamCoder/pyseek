import sys
import time
from index_engine import boolean_lookup, build_index
from loader import load_documents
from query_parser import parse_query
from ranker import rank_documents
from snippet_extractor import extract_snippet
from storage import load_index, save_index


def run_cli(docs_dir="./sample_docs", cache_path="index_cache.json"):
    docs = load_documents(docs_dir)
    index_data = load_index(cache_path)
    if index_data is None or index_data["doc_count"] != len(docs):
        t0 = time.perf_counter()
        index_data = build_index(docs)
        save_index(index_data, cache_path)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"Indexed {len(docs)} documents in {elapsed:.2f} ms")
    else:
        print(f"Loaded cached index ({index_data['doc_count']} documents)")

    while True:
        raw = input("\npyseek> ").strip()
        if not raw:
            continue
        if raw == ":exit":
            break
        if raw == ":stats":
            print(f"Docs: {index_data['doc_count']} | Unique terms: {len(index_data['inverted'])}")
            continue
        if raw == ":reindex":
            docs = load_documents(docs_dir)
            index_data = build_index(docs)
            save_index(index_data, cache_path)
            print("Index rebuilt and saved.")
            continue

        t0 = time.perf_counter()
        parsed = parse_query(raw)
        hits = boolean_lookup(index_data, parsed)
        active_terms = parsed["include"] | parsed["optional"]
        ranked = rank_documents(hits, active_terms, index_data)
        ms = (time.perf_counter() - t0) * 1000

        if not ranked:
            print(f"No matches found ({ms:.2f} ms)")
            continue
        for rank, (doc_id, score) in enumerate(ranked, start=1):
            preview = extract_snippet(docs[doc_id], active_terms)
            print(f"{rank}. {doc_id} (score: {score}) -> {preview}")
        print(f"Found {len(hits)} matching docs in {ms:.2f} ms")


if __name__ == "__main__":
    target_dir = sys.argv[1] if len(sys.argv) > 1 else "./sample_docs"
    run_cli(target_dir)
