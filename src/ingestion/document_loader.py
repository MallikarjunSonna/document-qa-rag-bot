from pathlib import Path

from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
)

from docx import Document as DocxDocument

from src.utils.logger import logger


class DocumentLoader:

    @staticmethod
    def load_pdf(file_path: str):
        try:
            loader = PyPDFLoader(file_path)
            docs = loader.load()

            logger.info(f"Loaded PDF: {file_path}")

            return docs

        except Exception as e:
            logger.error(f"PDF Load Error: {e}")
            return []

    @staticmethod
    def load_txt(file_path: str):
        try:
            loader = TextLoader(file_path, encoding="utf-8")
            docs = loader.load()

            logger.info(f"Loaded TXT: {file_path}")

            return docs

        except Exception as e:
            logger.error(f"TXT Load Error: {e}")
            return []

    @staticmethod
    def load_docx(file_path: str):

        try:
            doc = DocxDocument(file_path)

            text = "\n".join(
                paragraph.text
                for paragraph in doc.paragraphs
                if paragraph.text.strip()
            )

            document = Document(
                page_content=text,
                metadata={
                    "source": Path(file_path).name,
                    "page": 1
                }
            )

            logger.info(f"Loaded DOCX: {file_path}")

            return [document]

        except Exception as e:
            logger.error(f"DOCX Load Error: {e}")
            return []

    @classmethod
    def load_documents(cls, folder_path: str):

        all_docs = []

        folder = Path(folder_path)

        for file in folder.iterdir():

            suffix = file.suffix.lower()

            if suffix == ".pdf":
                all_docs.extend(cls.load_pdf(str(file)))

            elif suffix == ".txt":
                all_docs.extend(cls.load_txt(str(file)))

            elif suffix == ".docx":
                all_docs.extend(cls.load_docx(str(file)))

        logger.info(f"Total documents loaded: {len(all_docs)}")

        return all_docs