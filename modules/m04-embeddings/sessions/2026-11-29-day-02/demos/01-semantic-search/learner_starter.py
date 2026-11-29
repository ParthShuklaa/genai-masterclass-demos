"""Complete the TODOs in order using the prompts in LEARNER_LAB.md."""

from core import keyword_search, load_documents
from engine import load_model


def embed_documents(model, documents):
    """Return one normalized embedding per document, in dataset order."""
    # TODO 1: Extract the text fields and encode them in one batch.
    raise NotImplementedError("TODO 1: embed the documents")


def embed_query(model, query):
    """Return one normalized vector for a non-blank query."""
    # TODO 2: Reject blank queries and use the same model as the documents.
    raise NotImplementedError("TODO 2: embed the query")


def build_index(documents, vectors):
    """Return an in-memory Chroma 1.x collection with cosine distance."""
    # TODO 3: Create the collection and add IDs, text, vectors, and categories.
    raise NotImplementedError("TODO 3: build the vector index")


def search_index(collection, query_vector):
    """Return Chroma's raw query result for up to three matches."""
    # TODO 4: Send one query vector and request documents, metadata, and distances.
    raise NotImplementedError("TODO 4: query the collection")


def show_matches(results):
    """Print each result's ID, category, text, distance, and similarity."""
    # TODO 5: Read the first query's result lists and convert the distances.
    raise NotImplementedError("TODO 5: display the ranked results")


if __name__ == "__main__":
    documents = load_documents()
    query = "affordable running shoes"
    print(f"Query: {query}")
    print(f"Keyword matches: {len(keyword_search(query, documents))}")

    model = load_model()
    vectors = embed_documents(model, documents)
    print(f"Document matrix: {vectors.shape}")
    query_vector = embed_query(model, query)
    print(f"Query vector: {query_vector.shape}")

    collection = build_index(documents, vectors)
    print(f"Indexed documents: {collection.count()}")
    results = search_index(collection, query_vector)
    show_matches(results)
