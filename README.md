# 📝 AI Document Assistant (RAG Chatbot)

A production-ready Retrieval-Augmented Generation (RAG) application that allows users to upload a PDF document and have an interactive, context-aware chat about its contents. Powered by a **Streamlit** user interface and the **Google Gemini 2.5 Flash** model via LangChain.

## 🚀 Features
* **PDF Ingestion**: Automatically loads, extracts, and splits textual contents from PDFs.
* **Vector Embeddings**: Leverages Google's `text-embedding-004` model to vectorize document chunks.
* **Vector Store**: Uses ChromaDB for efficient semantic search indexing.
* **Conversational Interface**: A modern, ChatGPT-like conversational UI built using Streamlit.


## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd "QA Bot"
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Setup

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key
```

## Running the Application

```bash
streamlit run app.py
```

The application will be available at:
- **Local**: http://localhost:8501/


## 🛠️ Project Structure

```text
QA Bot/
│
├── rag/
│   ├── __init__.py
│   ├── embedding.py    # Configures text-embedding-004
│   ├── loader.py       # Handles PDF parsing via PyPDFLoader
│   ├── splitter.py     # Splits text using RecursiveCharacterTextSplitter
│   ├── vectorstore.py  # Manages ChromaDB instances and blocks tracking telemetry
│   └── retriever.py    # Builds the LangChain retrieval QA chain with Gemini 2.5 Flash
│
├── temp_uploads/       # Temporary folder for local file streaming storage
├── app.py              # Main Streamlit application entry point
└── README.md           # Project documentation