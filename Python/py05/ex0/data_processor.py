from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):

    def __init__(self) -> None:
        self._buffer: list[tuple[int, str]] = []
        self._proc_rank = 0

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


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")
    nptest = NumericProcessor()
    tptest = TextProcessor()
    lptest = LogProcessor()
    print("Testing Numeric Processor...")
    print("Trying to validate input '42':", nptest.validate(42))
    print("Trying to validate input 'Hello':", nptest.validate("Hello"))
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        nptest.ingest('foo')  # type: ignore
    except ValueError as ve:
        print("Caught an exception:", ve)
    print("Processing data: [1, 2, 3, 4, 5]")
    nptest.ingest([1, 2, 3, 4, 5])
    print("Extracting 3 values...")
    num = 0
    while num < 3:
        data = nptest.output()
        print(f"Numeric value {data[0]}: {data[1]}")
        num += 1

    print("\nTesting Text Processor...")
    print("Trying to validate input '42':", tptest.validate(42))
    print("Trying to validate input 'word':", tptest.validate("word"))
    print("Processing data: ['Hello', 'Nexus', 'World']")
    tptest.ingest(['Hello', 'Nexus', 'World'])
    print("Extracting 2 values...")
    num = 0
    while num < 2:
        data = tptest.output()
        print(f"Text value {data[0]}: {data[1]}")
        num += 1

    print("\nTesting Log Processor...")
    print("Trying to validate input 'Hello':", lptest.validate("Hello"))
    valid_log = {"test": "result", "start": "finish"}
    print("Trying to validate valid log input:", lptest.validate(valid_log))
    logs = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server",
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access!!",
        },
    ]
    print("Processing data:", logs)
    lptest.ingest(logs)
    print("Extracting 2 values...")
    num = 0
    while num < 2:
        data = lptest.output()
        print(f"Log entry {data[0]}: {data[1]}")
        num += 1
