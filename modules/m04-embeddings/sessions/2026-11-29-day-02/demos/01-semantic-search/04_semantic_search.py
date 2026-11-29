from engine import *
docs=load_documents(); model=load_model(); vectors=encode_documents(model,docs)
for doc,score in semantic_search(model,docs,vectors,'affordable running shoes',3):
    print(f'{score:.3f}',doc['text'])
