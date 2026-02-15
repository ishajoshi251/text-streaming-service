import time
from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse

from app.providers.manager import ProviderManager
from app.core.config import PROVIDER_TIMEOUT_SECONDS
from app.core.logging import logger

router = APIRouter()
MAX_TOTAL_FAILURES = 2


async def event_stream(request: Request, user_input: str):
    manager = ProviderManager()
    provider = manager.current()
    failure_count = 0

    while True:
        start_time = time.time()

        yield f"event: system\ndata: Using provider {provider.name}\n\n"
        logger.info(f"Using provider {provider.name}")

        try:
            async for token in provider.stream_text(user_input):

                if await request.is_disconnected():
                    logger.info("Client disconnected")
                    return

                if time.time() - start_time > PROVIDER_TIMEOUT_SECONDS:
                    raise TimeoutError("Provider latency exceeded")

                yield f"data: {token}\n\n"

            yield "event: end\ndata: stream_completed\n\n"
            return

        except Exception as e:
            failure_count += 1
            logger.warning(f"{provider.name} failed: {e}")

            yield (
                "event: system\n"
                f"data: Provider {provider.name} failed, switching dynamically\n\n"
            )

            if failure_count >= MAX_TOTAL_FAILURES:
                yield (
                    "event: system\n"
                    "data: Switched dynamically multiple times. Stopping stream.\n\n"
                )
                yield "event: end\ndata: stream_stopped\n\n"
                return

            provider = manager.switch()

@router.get("/stream")
async def stream(request: Request, input: str = ""):

    return StreamingResponse(
        event_stream(request, input),
        media_type="text/event-stream",
    )

