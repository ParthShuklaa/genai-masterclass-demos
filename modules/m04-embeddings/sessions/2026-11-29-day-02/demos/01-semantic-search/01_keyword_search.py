from core import load_documents, keyword_search

if __name__ == '__main__':
    documents = load_documents()
    for query in ('running shoes', 'jogging footwear'):
        results = keyword_search(query, documents)
        print(f'{query!r} -> {results}')
