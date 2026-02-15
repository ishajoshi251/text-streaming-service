import asyncio
import random
from .base import InferenceProvider


class ProviderA(InferenceProvider):
    name = "ProviderA"

    DATASET = {
        "microservice": (
            "A microservice is an architectural style where an application "
            "is built as a collection of small, independent services. "
            "Each service runs its own process and communicates using lightweight protocols."
        )
    }

    async def stream_text(self, query: str):
        query = query.lower()

        if "microservice" in query:
            text = self.DATASET["microservice"]
        else:
            text = "No data available for this query."

        for char in text:
            await asyncio.sleep(0.06)
            yield char
