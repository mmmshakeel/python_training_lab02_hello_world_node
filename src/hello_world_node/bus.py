import asyncio
from collections import defaultdict
from typing import Any, AsyncIterator, DefaultDict


class MockBus:
    """
    Very small in-memory pub/sub bus for training purposes.

    - publish(topic, msg): fan-out message to all current subscribers
    - subscribe(topic): async generator yielding messages for that topic
    """

    def __init__(self) -> None:
        self._topics: DefaultDict[str, list[asyncio.Queue[Any]]] = defaultdict(list)

    def publish(self, topic: str, msg: Any) -> None:
        """
        Publish a message to all current subscribers of the topic.
        """
        for queue in list(self._topics.get(topic, [])):
            queue.put_nowait(msg)

    async def subscribe(self, topic: str) -> AsyncIterator[Any]:
        """
        Subscribe to a topic and receive messages asynchronously.
        """
        queue: asyncio.Queue[Any] = asyncio.Queue()
        self._topics[topic].append(queue)

        try:
            while True:
                message = await queue.get()
                yield message
        finally:
            self._topics[topic].remove(queue)
