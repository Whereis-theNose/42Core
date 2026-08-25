from typing import Any
from abc import ABC, abstractmethod
import typing
from typing import Protocol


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

    def output_pipeline(self, nb: int, plugin: "ExportPlugin") -> None:
        for processor in self.processors:
            exported: list[tuple[int, str]] = []

            while len(exported) < nb and len(processor._buffer) > 0:
                exported.append(processor.output())

            if exported:
                plugin.process_output(exported)


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CsvPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join(value for _, value in data))


class JsonPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        parts: list[str] = []

        for rank, value in data:
            parts.append(f'"item_{rank}": "{value}"')

        print("JSON Output:")
        print("{" + ", ".join(parts) + "}")


if __name__ == "__main__":
    csvplug = CsvPlugin()
    jsplug = JsonPlugin()
    print("=== Code Nexus - Data Pipeline ===\n")
    print("Initialize Data Stream")
    stream = DataStream()
    stream.print_processors_stats()
    print("\nRegistering Processors")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())
    print(
        "\nSend first batch of data on stream:"
    " ['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', " \
    "'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO'," \
    " 'log_message': 'User wil isconnected'}], 42, ['Hi', 'five']]"
    )
    data = ['Hello world', [3.14, -1, 2.71],
             [{'log_level': 'WARNING',
                'log_message': 'Telnet access! Use ssh instead'},
                  {'log_level': 'INFO', 'log_message': 'User wil isconnected'}],
                    42, ['Hi', 'five']]
    stream.process_stream(data)
    stream.print_processors_stats()
    print("\nSend 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, csvplug)
    stream.print_processors_stats()
    print("\nSend another batch of data: "
    "[21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'], "
    "[{'log_level': 'ERROR', 'log_message': '500 server crash'}, "
    "{'log_level': 'NOTICE', 'log_message': 'Certificate expires in 10 days'}], "
    "[32, 42, 64, 84, 128, 168], 'World hello']")

    data_second = [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
                    [{'log_level': 'ERROR', 'log_message': '500 server crash'},
                      {'log_level': 'NOTICE', 'log_message': 'Certificate expires in 10 days'}],
                        [32, 42, 64, 84, 128, 168], 'World hello']
    stream.process_stream(data_second)
    stream.print_processors_stats()
    print("Send 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, jsplug)
    stream.print_processors_stats()