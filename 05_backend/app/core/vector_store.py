# app/core/vector_store.py

from qdrant_client import QdrantClient
from app.core.config import settings


class VectorStore:
    """
    Qdrant 向量資料庫連接管理類別。
    """

    def __init__(self):
        # 初始化 Qdrant 客戶端，連接到指定 URL 與 API Key
        self.client = QdrantClient(
            url=settings.VECTOR_DATABASE_PATH,
            api_key=settings.VECTOR_DATABASE_API_KEY,
        )

    async def close(self):
        """
        異步關閉 Qdrant 客戶端連線。
        """
        # 確保在應用程式關閉時釋放資源
        if self.client:
            await self.client.close()
