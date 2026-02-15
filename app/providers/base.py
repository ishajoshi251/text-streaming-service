from abc import ABC, abstractmethod
from typing import AsyncGenerator


class InferenceProvider(ABC):
    name: str

    @abstractmethod
    async def stream_text(self, query: str) -> AsyncGenerator[str, None]:
        pass
