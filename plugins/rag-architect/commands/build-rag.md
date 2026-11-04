---
description: Step-by-step guidance to build a RAG pipeline from scratch
---

# /build-rag

Build a complete RAG pipeline with best practices.

## What I Need

Tell me:
- What documents/data will you be querying?
- What's your use case (Q&A, search, chatbot)?
- Any technology preferences (LangChain, LlamaIndex, custom)?
- Scale expectations (documents, queries/day)?

## Workflow

### Step 1: Document Processing

I'll help you set up:
- Document loading (PDF, web, database)
- Chunking strategy based on content type
- Metadata extraction

### Step 2: Embedding & Indexing

We'll configure:
- Embedding model selection
- Vector store setup
- Index optimization

### Step 3: Retrieval Pipeline

I'll implement:
- Basic vector search
- Hybrid search (if needed)
- Reranking layer

### Step 4: Generation

We'll build:
- Prompt template
- Context formatting
- Citation handling

### Step 5: Evaluation

I'll set up:
- Test dataset creation
- Retrieval metrics
- Quality monitoring

## Architecture Options

**Simple RAG:**
```
Query → Embed → Search → Context → Generate → Answer
```

**Production RAG:**
```
Query → Cache Check → Hybrid Search → Rerank → Generate → Validate → Cache → Answer
```

## Quick Start Templates

**LangChain:**
```python
from langchain_chroma import Chroma  # pip install langchain-chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

vectorstore = Chroma.from_documents(docs, OpenAIEmbeddings())
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
llm = ChatOpenAI(model=CHAT_MODEL)  # CHAT_MODEL from your config

def answer(question: str) -> str:
    context = "\n\n".join(d.page_content for d in retriever.invoke(question))
    prompt = f"Answer using only this context. If it is not there, say so.\n\n{context}\n\nQuestion: {question}"
    return llm.invoke(prompt).content
```

**LlamaIndex:**
```python
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

documents = SimpleDirectoryReader("data").load_data()
index = VectorStoreIndex.from_documents(documents)
query_engine = index.as_query_engine()
```
