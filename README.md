<div align="center">
  <h1>Mini RAG System</h1>
  <p><strong>A compact retrieval-augmented generation notebook for document question answering.</strong></p>
  <p>
    <img alt="Jupyter" src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white">
    <img alt="FAISS" src="https://img.shields.io/badge/FAISS-2563EB?style=for-the-badge">
    <img alt="Groq" src="https://img.shields.io/badge/Groq-F55036?style=for-the-badge">
    <img alt="Databricks" src="https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white">
  </p>
</div>

---

## Overview

This project explores document-based question answering with Retrieval-Augmented Generation (RAG). It combines text embeddings and FAISS retrieval with an LLM response step.

## Retrieval flow

```text
Question  ->  Embedding  ->  FAISS search  ->  Relevant chunks  ->  LLM answer
```

## Stack

- Python and Jupyter
- Sentence Transformers for embeddings
- FAISS for similarity search
- Groq API with LLaMA for generation
- Databricks for development

## Open the notebook

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

Then open `Mini-rag system.ipynb` in Jupyter or Databricks and run the notebook cells. Provide any required API credentials through your environment or notebook secret manager; never commit them.

## UI preview

Install the requirements above and run `streamlit run app.py` to view the animated interface preview. The preview is front-end only; document indexing and answers are still run from the notebook.