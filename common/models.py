from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Request:
    id: int
    query: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    priority: int = 0
    retries: int = 0


@dataclass
class Response:
    id: int
    result: str
    latency: float
    worker_id: Optional[int] = None
    success: bool = True
    error: Optional[str] = None