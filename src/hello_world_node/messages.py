from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class HelloWorldV1:
    seq: int
    text: str
    ts: datetime
