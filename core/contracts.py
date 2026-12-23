from abc import ABC, abstractmethod
from typing import Any
from nexus.core.buffer import QueueBuffer

class DataProcessor(ABC):
    registry: list[type["DataProcessor"]] = []

    def __init_subclass__(cls, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        if not getattr(cls, "__abstractmethods__", None):
            cls.registry.append(cls)

    def __init__(self) -> None:
        self._storage: QueueBuffer[str] = QueueBuffer()
        self._rank: int = 0

    def _enqueue(self, item: str) -> None:
        self._storage.push(item)

    def output(self) -> tuple[int, str]:
        if not self._storage:
            raise IndexError("No data is available.")
        index: int = self._rank
        value: str = self._storage.pop()
        self._rank += 1
        return (index, value)

    def get_stats(self) -> tuple[int, int]:
        total_processors: int = self._rank + len(self._storage)
        remaining: int = len(self._storage)
        return (total_processors, remaining)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass
