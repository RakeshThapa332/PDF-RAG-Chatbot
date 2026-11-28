# 📄 PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that allows users to interact with PDF documents through natural language questions. It retrieves relevant information from the uploaded/document-loaded PDF and generates context-aware answers using an LLM.

Built with **Streamlit, LangChain, FAISS, Hugging Face Embeddings, Groq, and Llama 3.1**.

## 🚀 Features

- 📚 Ask questions about PDF documents in natural language.
- 🔍 Semantic search to retrieve relevant information from the document.
- 🧩 Text chunking for efficient document processing.
- 🧠 Hugging Face sentence embeddings for semantic understanding.
- ⚡ FAISS vector database for fast similarity search.
- 🤖 Groq-powered LLM for generating responses.
- 💬 Interactive chat interface built with Streamlit.
- 📌 Context-based answers to reduce hallucinations.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web interface |
| LangChain | RAG pipeline and component integration |
| FAISS | Vector storage and similarity search |
| Hugging Face | Text embeddings |
| Sentence Transformers | Embedding model |
| Groq | LLM inference |
| Llama 3.1 | Language model |
| PyPDF | PDF text extraction |

## 🧠 How It Works

1. **PDF Loading** – Extracts text from the PDF document.
2. **Text Splitting** – Splits extracted text into smaller chunks with overlapping content.
3. **Embedding Generation** – Converts chunks into numerical vectors using a Hugging Face embedding model.
4. **Vector Storage** – Stores embeddings in FAISS for efficient similarity search.
5. **Question Processing** – Takes the user's question and searches for relevant document chunks.
6. **Context Retrieval** – Retrieves the most relevant chunks based on semantic similarity.
7. **Answer Generation** – Sends the retrieved context and question to the Groq-hosted Llama model.
8. **Response** – Displays the generated answer through the Streamlit chat interface.


## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/RakeshThapa332/PDF-RAG-Chatbot.git
cd PDF-RAG-Chatbot
```

### 2. Install Pipenv

```bash
pip install pipenv
```

### 3. Install dependencies

```bash
pipenv install
```

### 4. Activate the virtual environment

```bash
pipenv shell
```

### 5. Configure environment variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [Groq Console](https://console.groq.com/keys).

> Never commit your actual API key or `.env` file to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔧 Configuration

| Component | Configuration |
|---|---|
| Embedding Model | `sentence-transformers/all-MiniLM-L6-v2` |
| Vector Database | FAISS |
| Chunk Size | 1000 characters |
| Chunk Overlap | 100 characters |
| Retrieved Chunks | Top 3 |
| LLM Provider | Groq |
| LLM Model | `llama-3.1-8b-instant` |

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used to access Groq's language model |

## 🎯 Use Cases

- Research paper exploration
- Academic document analysis
- PDF-based question answering
- Technical documentation assistance
- Information retrieval from lengthy documents

## 🔮 Future Improvements

- 📤 Upload multiple PDFs through the UI.
- 📑 Support multiple documents simultaneously.
- 💾 Persist vector databases between sessions.
- 📚 Display retrieved source chunks with answers.
- 🧠 Conversation memory for contextual follow-up questions.
- 📄 Support additional document formats.
- 🌐 Deploy the application online.


Computer Engineering Student | Exploring AI/ML, Software Engineering, and Web Development.

---

⭐ If you find this project interesting, consider giving it a star!
