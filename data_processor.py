import typing
from typing import Any
from abc import ABC, abstractmethod

class DataProcessor(ABC):
    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass
    
    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        pass

class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)): 
            return True
        if isinstance(data, list):
            return all(isinstance(item, (int, float)) for item in data)
        return False

class TextProcessor(DataProcessor):