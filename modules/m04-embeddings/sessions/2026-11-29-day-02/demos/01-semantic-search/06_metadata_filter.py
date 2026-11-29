from engine import *
docs=load_documents(); model=load_model(); vectors=encode_documents(model,docs)
collection=build_collection(docs,vectors)
for text,distance,metadata in retrieve(model,collection,'affordable running shoes',3,'Campaigns'):
    print(round(distance,3),text,metadata)
