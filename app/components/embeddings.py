"""
HuggingFace Embeddings Loader
-----------------------------

This module provides a utility function to initialize and return HuggingFace-based embedding models
for use in vector-based search, similarity tasks, or RAG pipelines (e.g., with LangChain).

Features:
- Uses `langchain_huggingface.HuggingFaceEmbeddings` wrapper.
- Loads the `sentence-transformers/all-MiniLM-L6-v2` model by default.
- Logs all major steps.
- Uses a custom exception handler for better traceability.

Usage:
    from app.services.embedding_loader import get_huggingface_embeddings
    embeddings = get_huggingface_embeddings()

Future Scope:
-------------
- Make model name configurable via environment variable or config file.
- Support GPU/CPU configuration via model kwargs.
- Add support for other embedding models (e.g., BGE, GTE, custom fine-tuned models).
- Add caching or memoization to avoid reloading models.
"""
from langchain_huggingface import HuggingFaceEmbeddings

from app.common.logger import get_logger
from app.common.custom_exception import CustomException
import os 

logger = get_logger(__name__)

def get_huggingface_embeddings():
    """
    Initializes and returns a HuggingFaceEmbeddings model instance.

    Returns:
        HuggingFaceEmbeddings: An embedding model ready to generate vector embeddings.

    Raises:
        CustomException: If there is any issue during model initialization.
    """
    try:
        logger.info("Initializing HuggingFace Embeddings model.")

        model_name = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")


        embeddings = HuggingFaceEmbeddings(model_name=model_name)

        logger.info(f"HuggingFace Embeddings model {model_name} initialized successfully.")

        return embeddings

    except Exception as e:
        error_message=CustomException("Error occured while loading embedding model" , e)
        logger.error(str(error_message))
        raise error_message





