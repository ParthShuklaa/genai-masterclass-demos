# Marketing search FAQ

Use these questions to review the [learner lab](LEARNER_LAB.md). The demo outputs come from the 15 synthetic marketing records. Workplace examples are illustrative scenarios.

## Keyword search and Python basics

### 1. What problem are we solving?

We want to retrieve existing product descriptions, campaigns, and customer feedback from a natural-language query. A merchandiser asking “What footwear did we promote to new runners?” might find a local running club campaign whose text says “entry-level footwear.”

### 2. Why does `running shoes` return no keyword matches while `jogging footwear` finds one?

The demo looks for the entire query as a continuous substring in each record's text. Document `1` contains “jogging footwear,” and no record contains the exact phrase “running shoes.” That makes substring search useful for precise text such as a campaign code like `SPRING-25`. It can miss a relevant record that uses different wording. [Keyword demo](01_keyword_search.py)

### 3. How do lists, dictionaries, loops, and return values work in the keyword demo?

A **list** holds all the documents. A **dictionary** describes one document with fields such as `id` and `text`. A **loop** visits each document. The **return value** is the list of matches the caller receives. For example, a campaign dashboard could display those returned records in a table, and show “No matches” when the list is empty. [Search function](core.py)

### 4. What does case-insensitive matching change?

`casefold()` makes `JOGGING FOOTWEAR` and `jogging footwear` compare the same way. The words and their order still matter in the demo. A merchandiser can type `FLEXLOOP` and match a description that says `FlexLoop`. Blank queries are rejected because the empty string would otherwise match every text.

## Vectors and embeddings

### 5. What is a vector, and how does cosine similarity compare two vectors?

A vector is an ordered list of numbers. Imagine two athletes starting at the same line. `[1, 2]` represents one unit east and two north. An athlete with `[2, 4]` runs twice as far in the same direction, giving cosine similarity `1`. An athlete running east `[1, 0]` and another running north `[0, 1]` form a right angle, giving `0`. Opposite directions give `-1`. The formula divides the dot product by the product of the two vector lengths. [Cosine demo](02_cosine_similarity.py)

### 6. Why reject zero vectors and mismatched dimensions?

A zero vector, such as an athlete who stays at the starting line, has no direction. Its zero length would make the denominator zero. Different dimensions prevent coordinate-by-coordinate comparison. For example, a warehouse search index containing 384-component vectors cannot directly compare them with a 768-component query vector.

### 7. What's the difference between a token, a token ID, and a sentence embedding?

A **token** is a piece of text. The demo tokenizer splits `footwear` into `foot` and `##wear`. A **token ID** is the vocabulary number assigned to that piece, such as `3329` for `foot`. A **sentence embedding** represents a whole piece of text as a vector of decimal values. A customer review can contain many tokens and still produce one vector for search.

### 8. What happens when we load and encode with `all-MiniLM-L6-v2`?

Loading makes the pretrained model and tokenizer available, downloading their files on the first uncached run. Encoding splits text into tokens, turns them into IDs, computes representations that depend on the surrounding text, and averages token representations into one vector while excluding padding. For example, a support team can encode existing ticket summaries on CPU using cached weights. The demo uses no paid API. [Embedding demo](03_embeddings.py)

### 9. What does `(15, 384)` mean, and why normalize?

The matrix has 15 rows, one per marketing document, and 384 columns, one per model output component. A single query string produces a vector of shape `(384,)`. Normalization scales each nonzero vector to length 1 while preserving its direction, so the dot product of two normalized vectors equals their cosine similarity. A catalog can use the same comparison for a two-word query and a full product description.

### 10. Why use the same model for documents and queries?

The model defines the coordinate system used by both vectors. Two different models can produce the same number of components while assigning them different meanings. If a retailer changes embedding models, it should re-embed the catalog before comparing it with queries from the new model.

## Semantic ranking and ChromaDB

### 11. What makes a search semantic, and when is keyword search still useful?

Semantic search ranks documents by how closely their embeddings match the query embedding. “Affordable running shoes” can retrieve “Affordable jogging footwear for beginner runners.” Exact codes such as `SKU-RUN-042` are a good fit for keyword lookup. A catalog can support both so users can search by product code or describe what they need. [Semantic search demo](04_semantic_search.py)

### 12. What does a ChromaDB collection store?

A collection is a named group of indexed records. In this demo, each record has an ID, original text, normalized embedding, and category metadata. The embedding supports ranking, the ID identifies the record, and the text and category make the result readable. An in-memory collection is recreated when the script restarts. A retailer that needs a reusable index across restarts would use persistent storage. [Chroma demo](05_chromadb.py)

### 13. What's the difference between a vector index and metadata?

The **vector index** helps find nearby vectors efficiently. Chroma's local HNSW index uses a graph of nearby vectors to support approximate nearest-neighbor search. **Metadata** describes each record and can restrict which results qualify. A marketer can search for “entry-level footwear” while filtering to `Campaigns`, even if product descriptions would otherwise score higher. [Filtering demo](06_metadata_filter.py)

### 14. What does top-K mean, and can a query return fewer than K records?

Top-K requests up to K nearest results. The demo asks for three and gets IDs `1`, `4`, and `2` for “affordable running shoes.” A search limited to a category with only two records can return at most two. For a single query, Chroma groups the matching IDs, texts, metadata, and distances under the first result entry, accessed with `[0]`.

### 15. What's the difference between cosine distance and cosine similarity?

With the demo's cosine configuration, Chroma returns `distance = 1 - similarity`. A lower distance and a higher similarity both indicate closer vector directions. The first result has distance about `0.197` and similarity about `0.803`. That score measures alignment. It gives a merchandiser no estimate of the probability the result is relevant.

### 16. How can I tell whether semantic search is helping?

Write down a few realistic queries and mark the records you would want to find. Compare the first three keyword and vector results, recording useful hits and misses. For example, document `1` is a strong product match for “affordable running shoes.” Document `4` is useful feedback about runners' preferences, but a product-only task may call for a category filter. Top-K alone can still return weak matches, so judge the results against the business task.

## Check your understanding

- Explain why the athlete who runs twice as far can still have cosine similarity `1`.
- Trace one marketing record from JSON text to an indexed vector and back to the displayed result.
- Predict how the results change when “affordable running shoes” is restricted to `Products`. Run the query and explain which result was removed and why.
