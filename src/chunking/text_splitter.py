from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.utils.config import settings
from src.utils.logger import logger


class ChunkProcessor:

    @staticmethod
    def split_documents(documents):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.CHUNK_SIZE,
            chunk_overlap=settings.CHUNK_OVERLAP,
            length_function=len,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

        chunks = splitter.split_documents(documents)

        logger.info(f"Created {len(chunks)} chunks")

        return chunks