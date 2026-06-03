import asyncio
from datetime import datetime
from typing import Final

from .bus import MockBus
from .messages import HelloWorldV1

TOPIC_HELLO_V1: Final[str] = "astronaut/hello_world/v1"


class HelloWorldNode:
    """
    A small async node with:
    - one publisher task
    - one subscriber task
    """

    def __init__(
        self,
        bus: MockBus,
        node_name: str = "hello_world_node",
        interval: float = 1.0,
    ) -> None:
        self.bus = bus
        self.node_name = node_name
        self.interval = interval
        self._seq = 0

    async def publisher(self) -> None:
        """
        Publish a HelloWorldV1 message every `interval` seconds.
        """
        while True:
            await asyncio.sleep(self.interval)

            self._seq += 1
            msg = HelloWorldV1(
                seq=self._seq,
                text=f"Hello from {self.node_name}",
                ts=datetime.utcnow(),
            )

            self.bus.publish(TOPIC_HELLO_V1, msg)

            print(
                f'PUBLISH topic={TOPIC_HELLO_V1} '
                f'seq={msg.seq} text="{msg.text}"'
            )

    async def subscriber(self) -> None:
        """
        Subscribe to the same topic and print received messages.
        """
        async for msg in self.bus.subscribe(TOPIC_HELLO_V1):
            print(
                f"RECEIVE topic={TOPIC_HELLO_V1} "
                f"seq={msg.seq} ts={msg.ts.isoformat()}"
            )

    async def run(self) -> None:
        """
        Run publisher and subscriber concurrently.
        """
        publisher_task = asyncio.create_task(self.publisher(), name="publisher")
        subscriber_task = asyncio.create_task(self.subscriber(), name="subscriber")

        try:
            await asyncio.gather(publisher_task, subscriber_task)
        finally:
            publisher_task.cancel()
            subscriber_task.cancel()
            await asyncio.gather(
                publisher_task,
                subscriber_task,
                return_exceptions=True,
            )
            