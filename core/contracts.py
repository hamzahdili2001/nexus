from abc import ABC, abstractmethod
from typing import Any
from nexus.core.buffer import QueueBuffer

class DataProcessor(ABC):
    registery: list[type["DataProcessor"]]

    def __init_subclass__(cls, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        if issubclass(cls, DataProcessor):
            cls.registery.append(cls)

    def __init__(self) -> None:
        self._storage: QueueBuffer[str]
        self._rank: int = 0

    def _enqueue(item: str) -> None:
            pass

    def output(self) -> tuple[int, str]:
        if not self._storage:
            raise IndexError("No data is available.")
        index: int = self._rank
        value: str = self._storage.pop()
        self._rank += 1
        return (index, value)

    def get_stats(self) -> tuple[int, int]:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass



