# AccuKnox – AI Security Engineer Trainee: Assignment

**Lubna Shimreen** · lubnashimreen4@gmail.com · [github.com/lubna-03](https://github.com/lubna-03)

The full write-up is also in [`Lubna_Shimreen_AccuKnox_AI_Security_Engineer_Assignment.pdf`](Lubna_Shimreen_AccuKnox_AI_Security_Engineer_Assignment.pdf).

## How to run

```bash
pip install -r requirements.txt

python q1_books_api.py          # Q1: API -> SQLite -> display

python -m http.server 8000      # Q2 needs this running in a second terminal (local API)
python q2_student_scores.py     # Q2: fetch scores -> average -> student_scores.png

python q3_csv_to_sqlite.py      # Q3: users.csv -> users.db
```

The real outputs from my runs are saved in `q1_output.txt`, `q2_output.txt`, `q3_output.txt` and `student_scores.png`.

---

## Problem Statement 1

| # | File | What it does |
|---|------|--------------|
| 1 | [`q1_books_api.py`](q1_books_api.py) | Calls the Open Library API, keeps title / author / year, saves to SQLite. `UNIQUE(title, author)` + `INSERT OR IGNORE` means re-running does not create duplicates. |
| 2 | [`q2_student_scores.py`](q2_student_scores.py) | **Assumption:** no public student-scores API exists, so `students.json` is served as a local API. Bad records (blank name, score = "absent") are skipped, then the average is calculated and a bar chart is drawn. |
| 3 | [`q3_csv_to_sqlite.py`](q3_csv_to_sqlite.py) | Reads `users.csv`, skips rows with no name / invalid email, inserts with `?` placeholders (safe from SQL injection). Email is UNIQUE so duplicates are skipped. |

4. **Most complex Python code:** [RefactorRAG](https://github.com/lubna-03/RefactorRAG-) – 4 AI agents (LangGraph) that refactor messy Python into clean modules, using RAG (ChromaDB) for business rules and a test agent that runs the code and fixes errors.
5. **Most complex database code:** [customer_shopping_behavior_analysis](https://github.com/lubna-03/customer_shopping_behavior_analysis) – `customer_behaviour query.sql` (joins, subqueries, window functions) feeding a Power BI dashboard.

![Student scores](student_scores.png)

---

## Assignment 2

### 1. Self-rating

| LLM | Deep Learning | AI | ML |
|-----|---------------|----|----|
| **A** – built RAG + multi-agent apps | **B** – use pretrained models, not trained large nets | **B** – still learning AI security | **A** – churn (XGBoost), house price, forecasting |

### 2. Key parts of an LLM chatbot

**Flow:** user question → check input → find relevant documents → LLM writes answer → check output → reply.

- **Knowledge preparation (done once):** split documents into chunks, turn each chunk into an embedding, store in a vector database.
- **Retriever:** turns the question into an embedding and fetches the most similar chunks.
- **Prompt + LLM:** question + retrieved chunks + instructions go to the LLM, so it answers from real data instead of guessing.
- **Memory:** keeps the last few messages so follow-up questions make sense.
- **Guardrails:** block prompt injection and hide personal data on the way in; check the answer is grounded in the sources on the way out.
- **Monitoring:** log questions, answers, speed and cost; test answer quality regularly.

### 3. Vector databases

A vector database stores embeddings and finds the ones closest in meaning to a query, e.g. "pod blocked from internet" also finds "egress traffic denied by policy". It uses fast approximate search (HNSW) and metadata filters (customer, severity, date).

**Example problem:** a security assistant answering analysts' questions from runbooks, CVE notes and past alerts. Each customer's data must stay separate and stay on their own servers.

| Option | Good | Problem here |
|--------|------|--------------|
| ChromaDB | Easiest to start (used in RefactorRAG) | Better for prototypes |
| Pinecone | Fully managed, scales easily | Cloud only – security data leaves the company |
| pgvector | Lives inside Postgres | Slower at millions of vectors |
| **Qdrant** | **Open source, self-hosted, fast filtering, keyword + vector search** | – |

**Choice: Qdrant** – runs on-prem, filters by customer while searching so data never mixes, and hybrid search still matches exact CVE IDs.

---

## Assignment 3

**Project:** [RefactorRAG](https://github.com/lubna-03/RefactorRAG-)

- The AI-written code must actually run, so a test agent executes it and sends errors back for up to 3 fixes.
- It must follow company rules that are not in the code, so a RAG agent pulls those rules from ChromaDB.
- Four agents share one state in LangGraph, so one failed step must not break the whole pipeline.
