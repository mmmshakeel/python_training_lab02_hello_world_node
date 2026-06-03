import asyncio

from .bus import MockBus
from .node import HelloWorldNode


async def _main() -> None:
    bus = MockBus()
    node = HelloWorldNode(bus=bus, node_name="hello_world_node", interval=1.0)
    await node.run()


def main() -> None:
    try:
        asyncio.run(_main())
    except KeyboardInterrupt:
        print("Shutting down cleanly...")


if __name__ == "__main__":
    main()