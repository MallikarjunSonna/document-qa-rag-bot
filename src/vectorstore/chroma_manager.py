from langchain_chroma import Chroma

from src.embeddings.embedding_model import get_embedding_model
from src.utils.config import settings
from src.utils.logger import logger


class ChromaManager:

    @staticmethod
    def create_vectorstore(chunks):

        embeddings = get_embedding_model()

        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory=settings.CHROMA_DB_DIR
        )

        logger.info(
            f"Stored {len(chunks)} chunks in ChromaDB"
        )

        return vectorstore

    @staticmethod
    def load_vectorstore():

        embeddings = get_embedding_model()

        vectorstore = Chroma(
            persist_directory=settings.CHROMA_DB_DIR,
            embedding_function=embeddings
        )

        logger.info("Loaded existing ChromaDB")

        return vectorstore