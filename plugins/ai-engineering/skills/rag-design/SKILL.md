---
name: rag-design
description: Use when building or fixing retrieval for an LLM, such as question answering over documents, choosing chunking, embeddings, hybrid search or reranking, or when answers are wrong, outdated, missing sources or leak content a user should not see.
license: MIT
metadata:
  source: original
---

# RAG design

Most bad RAG answers are search failures. If the right passage is not in the context, no prompt will fix it.

## 1. Do you need it?

- Everything fits in the context and rarely changes: put it in the prompt.
- The answer is in a database: query it with a tool.
- The knowledge changes, is large, or needs sources: use retrieval.

## 2. Start with the questions

Collect 30 to 50 real questions with the passage that answers each. Include some with no answer in the documents, some that need two passages, and some using words the documents do not use. This set decides every choice below.

## 3. Prepare the documents

- Extract text and look at it. Tables, headers, scans and multi-column pages break quietly.
- Remove menus, footers and duplicates.
- Split on structure: headings, sections, whole tables, whole functions. Fixed sizes are the fallback.
- Keep with every chunk: document title, heading path, source link, date, version, who may read it.
- Add a short line that says where the chunk comes from. A paragraph that starts with "It also applies" is useless alone.

## 4. Search

Begin with keyword plus vector search, merged. Keywords find names, codes and error messages. Vectors find meaning. Then add only what the numbers justify:

| Symptom | Add |
|---|---|
| Right chunk is found but ranked low | A reranker over the top 50 or so |
| Users ask in their own words | Rewrite the query, or index likely questions |
| Questions with "latest", a region or a product | Metadata filters |
| Answers need several documents | Split the question, or let an agent search in steps |
| Chunk is right but lacks context | Return the surrounding section |

## 5. Permissions

Filter by the user's rights inside the search, before results reach the model. Never ask the model to hide things. Remove deleted and revoked documents from the index, and test that it happens.

Retrieved text is untrusted. It may contain instructions. Use `guardrails`.

## 6. Answer

- Answer only from the passages, and point to the one behind each claim.
- Say when the passages do not contain the answer. Test this case.
- When sources conflict, show both with their dates.
- Check in code that every cited ID was really retrieved.

## 7. Measure the halves separately

1. **Search:** is the right passage in the top k?
2. **Answer:** given the right passage, is the answer correct and supported?

Fix search first. Use `evaluate-rag`.

## 8. Keep it fresh

How often are documents re-indexed? How does a change or deletion get through? Re-embedding everything is needed when you change the embedding model, so store the model name and version with the index.

## Report

The question set, scores for search and answers before and after, choices with the number that justified each, cost and latency per question, and known gaps.
