# How the agent finds a definition

**Example question** · How do we calculate the reservation-to-order conversion rate?

[![LlamaIndex retrieves the three closest chunks using FAISS.](architecture/03-llamaindex-faiss.png)](architecture/03-llamaindex-faiss.svg)

## Build the index

On the first knowledge request, [KnowledgeRAG](../app/rag/service.py) loads the [metric definitions](../knowledge/kg_reservation_metrics.md) and [data model](../knowledge/kg_data_model.md). LlamaIndex splits the documents into chunks. The default embedding model produces a vector with 1,536 values for each chunk. The FAISS index uses the same dimension.

## Answer the question

The same model embeds the question. FAISS uses `IndexFlatL2` for an exact distance search. The [query engine](../app/rag/retrieval/retriever.py) retrieves the three nearest chunks and passes them to the language model. The agent reuses the index for subsequent questions.

The definition explains which orders count. For the actual campaign rate, follow the [analytics path](03_SQL_ANALYTICS.md).

[Loader](../app/rag/ingestion/loader.py) · [Embeddings](../app/rag/embeddings/embedder.py) · [FAISS index](../app/rag/vectorstore/faiss_store.py)
