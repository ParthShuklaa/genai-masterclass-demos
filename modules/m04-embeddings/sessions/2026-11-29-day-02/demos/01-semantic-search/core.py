import json, math
from pathlib import Path

def load_documents():
    return json.loads(Path(__file__).with_name('marketing_documents.json').read_text(encoding='utf-8'))

def keyword_search(query, docs):
    if not query.strip():
        raise ValueError('Enter a query')

    search_phrase = query.casefold()
    matches = []
    for document in docs:
        if search_phrase in document['text'].casefold():
            matches.append(document)
    return matches

def cosine(a, b):
    if len(a) != len(b):
        raise ValueError('Dimensions must match')

    length_a = math.hypot(*a)
    length_b = math.hypot(*b)
    if length_a == 0 or length_b == 0:
        raise ValueError('Zero vector')

    return sum((x / length_a) * (y / length_b) for x, y in zip(a, b))
