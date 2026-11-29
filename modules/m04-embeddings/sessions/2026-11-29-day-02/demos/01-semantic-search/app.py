import streamlit as st
from core import load_documents,keyword_search
from engine import load_model,encode_documents,build_collection,retrieve
st.title('Semantic Marketing Knowledge Assistant')
@st.cache_resource
def setup():
    docs=load_documents(); model=load_model()
    return model,build_collection(docs,encode_documents(model,docs))
query=st.text_input('Search','affordable running shoes')
category=st.selectbox('Category',['All','Products','Campaigns','Feedback','Technology'])
k=st.slider('Top K',1,5,3)
if st.button('Search'):
    if not query.strip(): st.warning('Enter a query')
    else:
        docs=load_documents()
        st.subheader('Exact substring matches')
        matches=keyword_search(query,[d for d in docs if category=='All' or d['category']==category])
        st.write([d['text'] for d in matches] or 'No exact matches')
        try:
            with st.spinner('Loading model and searching...'):
                model,collection=setup()
                results=retrieve(model,collection,query,k,None if category=='All' else category)
            st.subheader('Semantic results (lower cosine distance is closer)')
            for text,distance,metadata in results:
                st.write(text); st.caption(f"{metadata['category']} | distance {distance:.3f}")
            if not results: st.info('No documents in selected category')
        except Exception as e:
            st.error(f'Model/database error: {type(e).__name__}. Check terminal, network and dependencies.')
st.caption('Synthetic data. Retrieval only; not RAG or an agent.')
