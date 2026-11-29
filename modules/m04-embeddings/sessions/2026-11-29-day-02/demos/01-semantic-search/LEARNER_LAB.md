# Build a marketing search engine with embeddings and ChromaDB

Complete five small functions in [learner_starter.py](learner_starter.py). By the end, you'll be able to explain how a query becomes a vector, what a vector database stores, and why vector search can find a record that keyword search misses.

Use the [marketing search FAQ](FAQ.md) to review the concepts and test your understanding.

## Get started

Use Python 3.11 and open a terminal in the repo folder. Install the following into your active Python environment or reuse the environment from the demo.

```text
python -m pip install "sentence-transformers>=3,<6" "chromadb>=1.0,<2"
python learner_starter.py
```

The first model load needs internet access to download the weights. The lab uses `all-MiniLM-L6-v2` on CPU and requires no API key. Initially, the script prints zero keyword matches and stops at TODO 1. After you finish each function, rerun it. A later TODO stopping the script is expected.

If your prompting assistant can edit files, start with this instruction:

> Act as my Python tutor. Read learner_starter.py and help me with one TODO at a time. Ask me to predict the output, then give me one hint. Wait for my attempt before reviewing it. Explain any correction and leave the other TODOs for me.

## 1. Turn document text into embeddings

**Try prompting:** “Help me sketch TODO 1. What does the model receive and how can I check that the rows still match the dataset order?”

<details>
<summary>Hint</summary>

Collect the `text` field from each dictionary in dataset order. Pass the list to `model.encode` with `normalize_embeddings=True`. Normalizing gives each vector length 1 while keeping its direction.

</details>

**Check:** The matrix shape is `(15, 384)`. Inspect the first five values of row 0 and compute the length of that row. Explain how the row differs from a list of token IDs, which identify individual pieces of text in a vocabulary.

## 2. Embed the search query

**Try prompting:** “Help me test TODO 2 for one normal query and one blank query. Why do I need the same model for both documents and queries?”

<details>
<summary>Hint</summary>

Use `strip()` to detect an empty or whitespace-only query and raise `ValueError`. Pass a single string to `model.encode` and enable normalization again.

</details>

**Check:** The query vector has shape `(384,)` and length close to 1. A string containing only spaces raises `ValueError`.

## 3. Create and populate the vector collection

**Try prompting:** “For ChromaDB 1.x, tell me which arguments belong to collection creation and which belong to adding records. Give me the argument names first.”

<details>
<summary>Hint</summary>

Start with `chromadb.EphemeralClient()`. Set `configuration={"hnsw": {"space": "cosine"}}` and `embedding_function=None` when you create the collection. Supply parallel lists to `add` using `ids`, `documents`, `embeddings`, and `metadatas`. Convert the vector matrix with `tolist()` and give each record its own `{"category": ...}` dictionary.

</details>

**Check:** The count is 15. Use `collection.get(ids=["1"])` to check that record 1 has its original text and the `Products` category. Explain how a vector index helps locate nearby vectors and how the category could narrow the search.

## 4. Retrieve the three nearest records

**Try prompting:** “Help me reason about the nesting in ChromaDB's query input and output. Where does a single 384-component vector go, and where are its three result IDs?”

<details>
<summary>Hint</summary>

`query_embeddings` expects a batch. Wrap `query_vector.tolist()` in an outer list. Set `n_results=3` and request `documents`, `metadatas`, and `distances` with `include`. Chroma includes IDs automatically.

</details>

**Check:** For `affordable running shoes`, expect IDs `1`, `4`, and `2` in that order with the supplied dataset and model. Check that each list of results has an outer entry for the single query.

## 5. Read and explain the scores

**Try prompting:** “Help me trace the first Chroma result from ID to text and score. If cosine distance is 0.20, what similarity should I display and which direction should each score sort?”

<details>
<summary>Hint</summary>

Take the first batch entry from each result field. Use `zip()` to group the fields for each record. Chroma ranks smaller cosine distances first. Calculate cosine similarity as `1 - distance`.

</details>

**Check:** The first result should be “Affordable jogging footwear for beginner runners,” with distance near `0.197` and similarity near `0.803`. Explain why `0.803` measures vector alignment and cannot be read as a probability of relevance.

## Apply what you learned

- Try `running shoes` and `jogging footwear`. Compare keyword matches with the top three vector results. Which records are relevant, and which do you think should rank lower?
- Add an optional category filter with Chroma's `where` argument. Start with `Products`, then try `Feedback`. Explain why a filter can return fewer than three records.
- Once you finish, compare your version with [03_embeddings.py](03_embeddings.py) and [05_chromadb.py](05_chromadb.py). Explain one thing you'd keep from each approach.
