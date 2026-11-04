---
description: Evaluate RAG pipeline quality with comprehensive metrics
---

# /eval-rag

Run comprehensive evaluation on your RAG pipeline.

## What I Need

Tell me:
- Do you have a test dataset? (queries + expected answers)
- What metrics matter most? (accuracy, latency, cost)
- Current retrieval/generation setup?

## Evaluation Steps

### Step 1: Test Dataset

I'll help you create or validate your test dataset:
- Query variety (simple, complex, edge cases)
- Ground truth answers
- Relevant document mappings

### Step 2: Retrieval Metrics

Measure retrieval quality:
- **Recall@k** - Are relevant docs in top-k?
- **MRR** - How high do relevant docs rank?
- **NDCG** - Quality of ranking order

### Step 3: Generation Metrics

Assess answer quality:
- **Faithfulness** - Is answer grounded in context?
- **Relevance** - Does answer address the question?
- **Correctness** - Is answer factually correct?

### Step 4: System Metrics

Track operational performance:
- **Latency** - p50, p95, p99 response times
- **Cost** - Per-query LLM/embedding costs
- **Throughput** - Queries per second

## Quick Evaluation

Use the `rag-evaluation` skill for the full code. In short:

- **Retrieval:** compute recall@k, precision@k, MRR, and NDCG from the document IDs your retriever returns against labeled relevant IDs (no LLM needed).
- **Generation:** score faithfulness, context precision, and context recall with RAGAS. As documented at the time of writing (RAGAS 0.4.x), new projects use the classes in `ragas.metrics.collections` with an LLM from `ragas.llms.llm_factory`; check https://docs.ragas.io for the version you install.

```python
from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.metrics.collections import Faithfulness

judge = llm_factory(CHAT_MODEL, client=AsyncOpenAI())  # CHAT_MODEL from your config
result = await Faithfulness(llm=judge).ascore(
    user_input=question, response=answer, retrieved_contexts=contexts
)
print(result.value)
```

## Targets

There are no universal benchmark targets. Record a baseline on your own labeled dataset, set targets per metric from it, and treat drops below the baseline as regressions.

## Output

I'll provide:
- Metric scores with comparisons
- Failure case analysis
- Specific improvement recommendations
