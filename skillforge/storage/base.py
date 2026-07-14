"""Abstract storage backend interface."""
from abc import ABC, abstractmethod
from typing import List

class StorageBackend(ABC):
    @abstractmethod
    def write(self, path: str, content: str) -> None:
        pass
    
    @abstractmethod
    def read(self, path: str) -> str:
        pass
    
    @abstractmethod
    def list(self, prefix: str) -> List[str]:
        pass
    
    @abstractmethod
    def delete(self, path: str) -> None:
        pass
    
    @abstractmethod
    def exists(self, path: str) -> bool:
        pass
