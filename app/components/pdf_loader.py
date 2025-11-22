"""
PDF Loader and Text Chunking Utility
------------------------------------

This module provides functionality to:
1. Load PDF files from a specified data directory using LangChain's PyPDFLoader.
2. Split the loaded documents into smaller text chunks using RecursiveCharacterTextSplitter.

Features:
- Validates existence of data directory.
- Logs every step using a centralized logger.
- Handles and logs exceptions using a custom exception class.
- Modular design for easy testing and reuse.

Usage:
    from app.services.pdf_loader import load_pdf_files, create_text_chunks

    documents = load_pdf_files()
    text_chunks = create_text_chunks(documents)

Future Scope:
-------------
- Extend support for additional document types (e.g., DOCX, TXT).
- Add file-level filtering (by size, metadata, etc.).
- Make chunking strategy configurable from environment or config file.
- Handle multilingual documents or OCR PDFs.
"""
import os
from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from app.common.logger import get_logger
from app.common.custom_exception import CustomException

from app.config.config import DATA_PATH, CHUNK_SIZE, CHUNK_OVERLAP 

logger = get_logger(__name__)

def load_pdf_files():
    """
    Loads all PDF files from the configured DATA_PATH directory.

    Returns:
        list: A list of LangChain Document objects.
              Returns an empty list if no files found or error occurs.
    """
    try:
        if not os.path.exists(DATA_PATH):
            raise CustomException(f"Data path {DATA_PATH} does not exist.")
        
        logger.info(f"Loading PDF files from directory: {DATA_PATH}")
        loader = DirectoryLoader(DATA_PATH, glob="*.pdf", loader_cls=PyPDFLoader)
        documents = loader.load()
        
        if not documents:
            logger.warning("No PDF documents found in the specified directory.")
        else:
            logger.info(f"Successfully Loaded {len(documents)} documents.")

        return documents
    
    except Exception as e:
        error_msg = CustomException(f"Error loading PDF files: {str(e)}")
        logger.error(str(error_msg))
        return []
    

def create_text_chunks(documents):
    """
    Splits loaded documents into text chunks using a recursive character splitter.

    Args:
        documents (list): A list of LangChain Document objects.

    Returns:
        list: A list of text chunks (documents), or empty list if error occurs.
    """
    try:
        if not  documents:
            raise CustomException("No documents provided for text chunking or found")
        
        logger.info(f"Splitting {len(documents)} documents into text chunks.")

        text_splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE,chunk_overlap=CHUNK_OVERLAP)
                                                       
        
        text_chunks = text_splitter.split_documents(documents)

        logger.info(f"Generated {len(text_chunks)} text chunks from documents.")

        return text_chunks

    except Exception as e:
        error_message = CustomException("Failed to generate chunks" , e)
        logger.error(str(error_message))
        return []



