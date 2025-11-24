import os
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.services.vector_store import add_documents_to_vector_store

def process_pdf(file_path: str):
    """
    Process a PDF file to extract text, split it into chunks, and store it in the vector store.
    """
    text = ""
    try:
        with open(file_path, "rb") as f:
            reader = PdfReader(f)
            for page in reader.pages:
                text += page.extract_text()
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_text(text=text)

    # Store chunks in vector store
    add_documents_to_vector_store(chunks)

    return chunks
