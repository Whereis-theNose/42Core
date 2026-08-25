from typing import Any
from abc import ABC, abstractmethod
import typing


class DataProcessor(ABC):

    def __init__(self) -> None:
        self._buffer: list[tuple[int, str]] = []
        self._proc_rank = 0
        self.processed = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        return self._buffer.pop(0)


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(item, (int, float)) for item in data)
        return isinstance(data, (int, float))

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper data, use int and float please")

        if isinstance(data, list):
            for item in data:
                self._buffer.append((self._proc_rank, str(item)))
                self._proc_rank += 1
        else:
            self._buffer.append((self._proc_rank, str(data)))
            self._proc_rank += 1

    def output(self) -> tuple[int, str]:
        return super().output()


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper data, use strings please")
        if isinstance(data, list):
            for item in data:
                self._buffer.append((self._proc_rank, item))
                self._proc_rank += 1
        else:
            self._buffer.append((self._proc_rank, data))
            self._proc_rank += 1

    def output(self) -> tuple[int, str]:
        return super().output()


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return all(
                isinstance(key, str) and isinstance(value, str)
                for key, value in data.items())
        if isinstance(data, list):
            return all(isinstance(entry, dict) and all(
                isinstance(key, str) and isinstance(value, str)
                for key, value in entry.items()) for entry in data)
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper data, use key:value please")
        if isinstance(data, list):
            entries = data
        else:
            entries = [data]
        for entry in entries:
            message = ": ".join(entry.values())
            self._buffer.append((self._proc_rank, message))
            self._proc_rank += 1

    def output(self) -> tuple[int, str]:
        return super().output()


class DataStream():
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for item in stream:
            was_processed = False

            for processor in self.processors:
                if processor.validate(item):
                    processor.ingest(item)
                    if isinstance(item, list):
                        processor.processed += len(item)
                    else:
                        processor.processed += 1
                    was_processed = True
                    break

            if not was_processed:
                print("Error - can't process element in stream:", item)

    def print_processors_stats(self) -> None:
        print("\n== DataStream statistics ==")
        if len(self.processors) != 0:
            for processor in self.processors:
                print(
                    f"{processor.__class__.__name__}:"
                    f"total {processor.processed} items processed, "
                    f"remaining {len(processor._buffer)} on processor"
                    )
        else:
            print("No processor found, no data")


if __name__ == "__main__":
    numeric = NumericProcessor()
    text = TextProcessor()
    logs = LogProcessor()

    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()

    print("\nRegistering Numeric Processor\n")
    stream.register_processor(numeric)
    print("Send first batch of data on stream: "
          "['Hello world', [3.14, -1, 2.71],"
          " [{'log_level': 'WARNING', "
          "'log_message': 'Telnet access! Use ssh instead'},"
          "{'log_level': 'INFO', 'log_message': 'User wil is connected'}],"
          " 42, ['Hi', 'five']]")
    batch = [
        'Hello world',
        [3.14, -1, 2.71],
        [{'log_level': 'WARNING',
          'log_message': 'Telnet access! Use ssh instead'},
         {'log_level': 'INFO',
          'log_message': 'User wil is connected'}],
        42,
        ['Hi', 'five']
         ]
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nRegistering other data pocessors")
    stream.register_processor(text)
    stream.register_processor(logs)
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nConsume some elements from the data"
          " processors: Numeric 3, Text 2, Log 1")
    print("Numeric:", end=", ")
    for _ in range(3):
        print(numeric.output(), end=", ")
    print("\nText:", end=", ")
    for _ in range(2):
        print(text.output(), end=", ")
    print("\nLog:", end=", ")
    for _ in range(1):
        print(logs.output())
    stream.print_processors_stats()
