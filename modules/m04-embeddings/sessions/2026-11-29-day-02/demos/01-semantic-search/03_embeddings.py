from engine import load_model, encode_documents
from core import load_documents

if __name__ == '__main__':
    documents = load_documents()
    model = load_model()
    vectors = encode_documents(model, documents)

    print(f'Device: {model.device}')
    print(f'First document: {documents[0]["text"]}')
    print(f'Shape: {vectors.shape}')
    components = ', '.join(f'{value:.8f}' for value in vectors[0, :5])
    print(f'First five components: [{components}]')
