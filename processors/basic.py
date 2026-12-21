from nexus.core.contracts import DataProcessor

class NumericProcessor(DataProcessor):

    def validate(self, data: int | float | list[int | float]) -> bool:
        pass

    def ingest(self, data: int | float | list[int | float]) -> None:
        pass


class TextProcessor(DataProcessor):

    def validate(self, data: str | list[str]) -> bool:
        pass

    def ingest(self, data: str | list[str]) -> None:
        pass


class LogProcessor(DataProcessor):

    def validate(self, data: dict | list[dict]) -> bool:
        pass

    def ingest(self, data: dict | list[dict]) -> None:
        pass
