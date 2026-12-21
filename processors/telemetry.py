from nexus.core.contracts import DataProcessor

class CoordProcessor(DataProcessor):

    def validate(self, data: tuple[int | float, int | float, int | float]) -> bool:
        pass

    def ingest(self, data: tuple[int | float, int | float, int | float]) -> None:
        pass


class EventProcessor(DataProcessor):

    def validate(self, data: tuple[str, str, str] | list[tuple[str, str, str]]) -> bool:
        pass

    def ingest(self, data: tuple[str, str, str] | list[tuple[str, str, str]]) -> None:
        pass
