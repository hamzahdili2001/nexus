from nexus.core.contracts import DataProcessor
import math as m
from typing import Any


class CoordProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if not data:
            return False
        if isinstance(data, tuple):
            if len(data) == 3:
                for i in data:
                    if not isinstance(i, (int, float)) or isinstance(i, bool):
                        return False
                return True
            return False
        if isinstance(data, list):
            for i in data:
                if  not isinstance(i, tuple):
                    return False
                else:
                    for cord in i:
                        if not isinstance(cord, (int, float)) or isinstance(cord, bool):
                            return False
                if isinstance(i, tuple) and len(i) != 3:
                    return False
            return True
        return False


    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("invalid data type for (CoordProcessor)")

        if isinstance(data, list):
            for cord in data:
                x, y, z = cord
                d: float = m.sqrt((x**2) + (y**2) + (z**2))
                self._enqueue(str(d))
        else:
            x, y, z = data
            d: float = m.sqrt((x**2) + (y**2) + (z**2))
            self._enqueue(str(d))


class EventProcessor(DataProcessor):

    def validate(self, data: tuple[str, str, str] | list[tuple[str, str, str]]) -> bool:
        pass

    def ingest(self, data: tuple[str, str, str] | list[tuple[str, str, str]]) -> None:
        pass
