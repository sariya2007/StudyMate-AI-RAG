# StudyMate AI

An AI study assistant that answers questions from your own PDF chapters, with numbered citations to the passages it used.

Built with Streamlit, Sentence Transformers and Google Gemini.

## Features

- Reads text from PDF files in the `data` folder
- Finds relevant passages using local embeddings (`all-MiniLM-L6-v2`)
- Generates answers with Gemini, instructed to use only the retrieved passages
- Caches the search index in the `store` folder for faster startup

## How it works

1. Each PDF page is split into chunks of up to 900 characters, with a 150-character overlap.
2. Each chunk is converted into an embedding on your computer.
3. The chunks most similar to your question are selected.
4. The question and those chunks are sent to Gemini, which writes the answer.

## Project structure

```
ai-study-assistant/
├── app.py        # Streamlit interface
├── rag.py        # PDF processing, search and answer generation
├── data/         # Your PDF files
└── store/        # Generated search index
```

## Requirements

- Python 3
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com)
- Internet connection

## Installation

Open a terminal in the project folder and run:

```bash
pip install streamlit sentence-transformers openai PyMuPDF numpy
```

## Usage

1. Put your PDF files in the `data` folder.
2. Start the app:

   ```bash
   streamlit run app.py
   ```

3. Open http://localhost:8501.
4. Enter your Gemini API key. The interface may still label this field "xAI API key".
5. Ask a question about your chapters.

## Configuration

| Setting | Default | Description |
|---|---|---|
| `GEMINI_MODEL` | `gemini-flash-latest` | Environment variable that selects the Gemini model |

The app still reads the API key from a variable named `XAI_API_KEY`. Put your Gemini key there if you set it manually.

## Troubleshooting

| Problem | Solution |
|---|---|
| `No PDF files found` | Add PDF files to the `data` folder. |
| `No readable text was extracted` | Scanned PDFs need OCR before use. |
| New PDFs are ignored | Delete the `store` folder and restart the app. |
| `Request timed out` | Check your internet or firewall, try another network, or use a lighter model. |
| `forrtl ... control-C event` | Appears when the app is stopped with Ctrl+C. |

## Privacy and security

- Your question and the selected PDF passages are sent to Google. On the free tier, Google may use them to improve its services. Do not use confidential documents.
- Never share your API key or upload it to GitHub.
- AI answers can be wrong. Verify important points against your textbook.
