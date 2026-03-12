# 📄 Multi-PDF AI Chatbot (RAG)

An AI-powered document assistant that allows users to upload **multiple PDFs** and ask questions about their content.

The system uses **Retrieval-Augmented Generation (RAG)** with **ChromaDB vector search and a Large Language Model** to provide accurate answers grounded in the uploaded documents.

---

# 🚀 Features

✅ Upload and query **multiple PDFs simultaneously**
✅ Extracts **text and tables** from documents
✅ **Semantic search using embeddings**
✅ **ChromaDB vector database** for fast retrieval
✅ **Source citation from the PDF** for transparency
✅ **ChatGPT-style conversational interface**
✅ **Supports HuggingFace models or local LLMs**

---

# 🧠 Architecture

```
User Uploads PDFs
        ↓
Text + Table Extraction
        ↓
Document Chunking
        ↓
Embeddings (Sentence Transformers)
        ↓
ChromaDB Vector Database
        ↓
Semantic Retrieval
        ↓
LLM (Mistral / Local Model)
        ↓
Answer + Source Context
```

This architecture follows the **Retrieval-Augmented Generation (RAG)** paradigm widely used in modern AI document assistants.

---

# 🛠️ Tech Stack

**Frontend**

* Streamlit

**AI / NLP**

* Sentence Transformers
* LangChain
* Hugging Face Hub
* Local LLM support

**Vector Database**

* ChromaDB

**PDF Processing**

* PyMuPDF
* pdfplumber

**Other Tools**

* FAISS (optional fallback)
* NumPy
* Python

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```
git clone https://github.com/YOUR_USERNAME/pdf-ai-chatbot.git
cd pdf-ai-chatbot
```

---

## 2️⃣ Create a Virtual Environment

```
python -m venv venv
```

Activate it:

### Windows

```
venv\Scripts\activate
```

### macOS / Linux

```
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

# ▶️ Running the Application

Start the Streamlit app:

```
streamlit run app.py
```

The application will open at:

```
http://localhost:8501
```

---

# 🔑 Hugging Face API Key

To use hosted models, add your Hugging Face API key in the sidebar.

You can generate one here:

https://huggingface.co/settings/tokens

---

# 📂 Project Structure

```
pdf-ai-chatbot
│
├── app.py
├── requirements.txt
├── README.md
├── data/
│
└── venv/
```

---

# 💡 Example Workflow

1. Upload multiple PDF documents
2. Ask questions such as:

```
"What is the main conclusion of the paper?"
```

3. The system:

* finds relevant document chunks
* retrieves them from the vector database
* generates an answer using the LLM
* shows the **source text from the document**

---

# 📌 Future Improvements

* Conversation memory
* Document highlighting in PDF viewer
* Deployment on Streamlit Cloud
* Support for Word, CSV, and websites
* Voice-based queries

---

# 👨‍💻 Author

**Harsh Bhardwaj**

AI / Software Development Enthusiast

---

# ⭐ Support

If you find this project useful, consider **starring the repository** ⭐
