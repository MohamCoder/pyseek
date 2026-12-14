import math


def rank_documents(candidates, query_terms, index_data, top_k=5):
    total_docs = index_data["doc_count"]
    scores = {}
    for doc_id in candidates:
        score = 0.0
        for term in query_terms:
            tf = index_data["tf"][doc_id].get(term, 0)
            df = len(index_data["inverted"].get(term, set()))
            idf = math.log((total_docs + 1) / (df + 1)) + 1.0
            score += tf * idf
        scores[doc_id] = round(score, 2)
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)[:top_k]
