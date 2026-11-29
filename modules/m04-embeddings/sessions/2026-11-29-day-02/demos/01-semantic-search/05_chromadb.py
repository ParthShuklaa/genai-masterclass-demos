from core import load_documents
from engine import build_collection, encode_documents, load_model


if __name__ == '__main__':
    documents = load_documents()
    model = load_model()
    vectors = encode_documents(model, documents)
    collection = build_collection(documents, vectors)

    query = 'affordable running shoes'
    query_vector = model.encode(query, normalize_embeddings=True)
    results = collection.query(
        query_embeddings=[query_vector.tolist()],
        n_results=3,
        include=['documents', 'metadatas', 'distances'],
    )

    print(f'Query: {query}')
    matches = zip(
        results['ids'][0],
        results['documents'][0],
        results['metadatas'][0],
        results['distances'][0],
    )
    for rank, (document_id, text, metadata, distance) in enumerate(matches, start=1):
        print(f'{rank}. ID {document_id} [{metadata["category"]}] {text}')
        print(f'   Cosine distance {distance:.4f} | Cosine similarity {1 - distance:.4f}')
