import streamlit as st
import fitz  # PyMuPDF
import pdfplumber
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from langchain.llms import HuggingFaceHub
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import os
import uuid
import base64

# Sidebar for API key
hf_api_key = st.sidebar.text_input("🔑 Enter Hugging Face API Key", type="password")

st.title("📖 PDF Q&A Chatbot")
st.write("Upload a PDF and ask questions based on its content!")

# Upload PDF
uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if not hf_api_key:
    st.warning("Please enter your Hugging Face API key to proceed.")
    st.stop()
else:
    os.environ["HUGGINGFACEHUB_API_TOKEN"] = hf_api_key

# Session state initialization
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "faiss_index" not in st.session_state:
    st.session_state.faiss_index = None

if "text_chunks" not in st.session_state:
    st.session_state.text_chunks = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Extract text
def extract_text_from_pdf(pdf_path):
    text = ""
    doc = fitz.open(pdf_path)
    for page in doc:
        text += page.get_text("text") + "\n"
    return text

# Extract tables
def extract_tables_from_pdf(pdf_path):
    tables = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            if table:
                tables.append("\n".join(["\t".join(row) for row in table]))
    return tables

# Create FAISS index
def create_faiss_index(text_data):
    text_chunks = [chunk for chunk in text_data.split("\n\n") if len(chunk) > 50]

    embeddings = np.array([embedding_model.encode(chunk) for chunk in text_chunks])

    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    return index, text_chunks

# Retrieve relevant chunks
def retrieve_relevant_text(query, index, text_chunks, top_k=3):

    query_embedding = np.array([embedding_model.encode(query)])

    distances, indices = index.search(query_embedding, top_k)

    return [text_chunks[i] for i in indices[0]]

# Load LLM
llm = HuggingFaceHub(
    repo_id="mistralai/Mistral-7B-Instruct-v0.3",
    model_kwargs={"temperature": 0.5}
)

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
Answer the question based only on the context below.

Context:
{context}

Question:
{question}

Answer:
"""
)

qa_chain = LLMChain(llm=llm, prompt=prompt)

# Process PDF
if uploaded_file:

    st.success("✅ PDF uploaded!")

    pdf_path = f"uploaded_{st.session_state.session_id}.pdf"

    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Show PDF preview
    pdf_bytes = uploaded_file.read()
    base64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")

    pdf_display = f"""
    <iframe src="data:application/pdf;base64,{base64_pdf}"
    width="700" height="800"
    type="application/pdf"></iframe>
    """

    st.markdown("### 📄 PDF Preview")
    st.markdown(pdf_display, unsafe_allow_html=True)

    # Extract content
    extracted_text = extract_text_from_pdf(pdf_path)
    extracted_tables = extract_tables_from_pdf(pdf_path)

    all_text_data = extracted_text + "\n".join(extracted_tables)

    index, text_chunks = create_faiss_index(all_text_data)

    st.session_state.faiss_index = index
    st.session_state.text_chunks = text_chunks

    st.success("✅ PDF processed! Ask questions below.")

# Show chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask something about the PDF"):

    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    if st.session_state.faiss_index:

        relevant_chunks = retrieve_relevant_text(
            prompt,
            st.session_state.faiss_index,
            st.session_state.text_chunks
        )

        context = "\n".join(relevant_chunks)

        answer = qa_chain.run({
            "context": context,
            "question": prompt
        })

        with st.chat_message("assistant"):

            st.markdown(answer)

            st.markdown("**📄 Source from PDF:**")

            for chunk in relevant_chunks:
                st.info(chunk[:500])

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    else:
        st.warning("Upload a PDF first.")