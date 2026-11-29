from core import load_documents

def load_model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2', device='cpu')

def encode_documents(model, docs):
    return model.encode([d['text'] for d in docs], normalize_embeddings=True)

def semantic_search(model, docs, vectors, query, k=3):
    if not query.strip(): raise ValueError('Enter a query')
    q=model.encode(query, normalize_embeddings=True)
    scores=vectors @ q
    return sorted(zip(docs, scores), key=lambda x: float(x[1]), reverse=True)[:k]

def build_collection(docs, vectors):
    import chromadb

    client = chromadb.EphemeralClient()
    collection = client.create_collection(
        name='marketing',
        configuration={'hnsw': {'space': 'cosine'}},
        embedding_function=None,
    )
    collection.add(
        ids=[document['id'] for document in docs],
        documents=[document['text'] for document in docs],
        embeddings=vectors.tolist(),
        metadatas=[{'category': document['category']} for document in docs],
    )
    return collection

def retrieve(model, collection, query, k=3, category=None):
    if not query.strip(): raise ValueError('Enter a query')
    if k<1: raise ValueError('Top K must be positive')
    args={'where':{'category':category}} if category else {}
    count=len(collection.get(**args)['ids']) if category else collection.count()
    if not count: return []
    result=collection.query(query_embeddings=[model.encode(query,normalize_embeddings=True).tolist()], n_results=min(k,count), **args)
    return list(zip(result['documents'][0],result['distances'][0],result['metadatas'][0]))
