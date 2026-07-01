# 📄 PDF RAG Chatbot

A production-ready Retrieval-Augmented Generation (RAG) chatbot built using LangChain, OpenAI Embeddings, and ChromaDB.

The application allows users to ask questions about a PDF document and generates answers using only the information available inside the document.

---

## 🚀 Features

- PDF Question Answering
- LangChain LCEL Pipeline
- OpenAI Embeddings
- Chroma Vector Database
- Persistent Vector Storage
- Modular Project Architecture
- Hallucination Prevention
- Easy to Extend

---

## 🏗️ Project Architecture

```
User Question
      │
      ▼
Retriever
      │
      ▼
Relevant Chunks
      │
      ▼
Prompt Template
      │
      ▼
OpenAI LLM
      │
      ▼
Final Answer
```

---

## 📂 Project Structure

```
pdf-rag-bot/

│── app.py
│── chatbot.py
│── config.py
│── ingest.py
│── prompts.py
│── requirements.txt
│── README.md
│── .gitignore
│── .env

├── data/
├── chroma_db/
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/pdf-rag-chatbot.git
```

Create virtual environment

```bash
python -m venv .venv
```

Activate virtual environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
OPENAI_API_KEY=your_api_key
```

---

## 📥 Create the Vector Database

Run

```bash
python ingest.py
```

This will

- Load the PDF
- Split into chunks
- Generate embeddings
- Store them inside ChromaDB

---

## 💬 Start the Chatbot

Run

```bash
python app.py
```

Example

```
Ask:
What is PCA?

Answer:
Principal Component Analysis...
```

---

## 🛠️ Technologies Used

- Python
- LangChain
- OpenAI API
- ChromaDB
- python-dotenv

---

## 📈 Future Improvements

- Streamlit UI
- Multi PDF Support
- Source Citation
- Conversation Memory
- Hybrid Search
- Docker Deployment

---

## 👨‍💻 Author

Ragul Pazhamalai