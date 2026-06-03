import asyncio
from datetime import datetime

import pytest

from hello_world_node.bus import MockBus
from hello_world_node.messages import HelloWorldV1
from hello_world_node.node import TOPIC_HELLO_V1


@pytest.mark.asyncio
async def test_publish_reaches_subscriber() -> None:
    bus = MockBus()

    async def collect_one():
        async for msg in bus.subscribe(TOPIC_HELLO_V1):
            return msg

    task = asyncio.create_task(collect_one())

    # Let the subscriber register first
    await asyncio.sleep(0)

    sent = HelloWorldV1(seq=1, text="Hello", ts=datetime.utcnow())
    bus.publish(TOPIC_HELLO_V1, sent)

    received = await asyncio.wait_for(task, timeout=1.0)

    assert received.seq == sent.seq
    assert received.text == sent.text
