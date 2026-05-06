class SimpleVectorStore:
    def __init__(self):
        self.documents = []

    def add_document(self, text: str):
        self.documents.append(text)

    def search(self, query: str):
        """
        Temporary naive retrieval:
        Returns first matching document containing query word.
        """
        query_lower = query.lower()

        for doc in self.documents:
            if query_lower in doc.lower():
                return doc

        return None


vector_store = SimpleVectorStore()