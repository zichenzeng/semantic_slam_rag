from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings

class KnowledgeAgent:
    def __init__(self):
        self.db = self._build_db()

    def _build_db(self):
        docs = [
            "mud terrain may cause slipping",
            "stairs require careful climbing",
            "unknown device may be dangerous",
            "clear path is safest"
        ]
        embeddings = OpenAIEmbeddings()
        return FAISS.from_texts(docs, embeddings)

    def query(self, text):
        results = self.db.similarity_search(text, k=2)
        return [r.page_content for r in results]
