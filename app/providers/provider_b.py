import asyncio
from .base import InferenceProvider


class ProviderB(InferenceProvider):
    name = "ProviderB"

    DATASET = {
        "microservice": (
            "Microservices are a software development approach where applications "
            "are composed of loosely coupled services. "
            "These services can be developed, deployed, and scaled independently."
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