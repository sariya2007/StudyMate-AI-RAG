# StudyMate AI — PDF Study Assistant

<p align="center"><strong>Ask questions from study PDFs and receive answers grounded in retrieved passages.</strong></p>
<p align="center">![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![RAG](https://img.shields.io/badge/Architecture-RAG-7C3AED) ![Embeddings](https://img.shields.io/badge/Embeddings-Sentence%20Transformers-0A7B83)</p>

## Overview
StudyMate AI extracts text from PDF chapters, creates local embeddings, retrieves passages relevant to a question and sends selected context to an AI model to draft an answer.

## Features
- Read PDFs from `data/`
- Split extracted text into overlapping chunks
- Semantic retrieval with `all-MiniLM-L6-v2`
- Context-grounded answer generation
- Cached local search index

## RAG workflow
```text
PDF chapters → Text extraction → Chunking → Local embeddings
Question → Similarity search → Relevant passages
         → xAI response with retrieved context
```

## Setup
```powershell
git clone https://github.com/sariya2007/StudyMate-AI-RAG.git
cd StudyMate-AI-RAG
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
The app uses xAI. The `.env.example` file defines `XAI_API_KEY` and `XAI_MODEL`; add your own xAI API key to `.env`, then run:
```bash
streamlit run app.py
```

## Add PDFs
Place PDF files in `data/`. Scanned PDFs may need OCR before their text can be retrieved.

## Privacy
Questions and selected passages are sent to the configured AI provider. Do not process confidential documents without permission. Never commit API keys or `.env`.

## Repository
[Open StudyMate AI](https://github.com/sariya2007/StudyMate-AI-RAG)
