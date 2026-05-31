from src.vectorstore.chroma_manager import ChromaManager


class Retriever:

    @staticmethod
    def get_relevant_chunks(
        query: str,
        k: int = 4
    ):

        vectorstore = ChromaManager.load_vectorstore()

        docs = vectorstore.similarity_search_with_score(
            query=query,
            k=k
        )

        return docs