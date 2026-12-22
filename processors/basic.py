from nexus.core.contracts import DataProcessor

class NumericProcessor(DataProcessor):

    def validate(self, data: int | float | list[int | float]) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        if isinstance(data, list):
            for item in data:
                if not isinstance(item, (int, float)) or isinstance(item, bool):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("invalid data type for a (NumericProcessor)")
        if isinstance(data, list):
            for i in data:
                self._enqueue(str(i))
        else:
            self._enqueue(str(data))


class TextProcessor(DataProcessor):

    def validate(self, data: str | list[str]) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            for item in data:
                if not isinstance(item, str):
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("invalid data type for a (TextProcessor)")
        if isinstance(data, list):
            for i in data:
                self._enqueue(str(i))
        else:
            self._enqueue(str(data))


class LogProcessor(DataProcessor):

    def validate(self, data: dict | list[dict]) -> bool:
        if isinstance(data, dict):
            return True
        if isinstance(data, list):
            for item in data:
                if not isinstance(item, dict):
                    return False
            return True
        return False

    def ingest(self, data: dict | list[dict]) -> None:
        if not self.validate(data):
            raise ValueError("invalid data type for a (LogProcessor)")
        if isinstance(data, list):
            for i in data:
                self._enqueue(i)
        else:
            self._enqueue(data)
