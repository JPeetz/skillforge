# skillforge/storage/base.py
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

class StorageBackend(ABC):
    """Abstract base for storage implementations."""

    @abstractmethod
    def write(self, bucket: str, key: str, data: Any) -> None:
        """Write data to storage."""
        pass

    @abstractmethod
    def read(self, bucket: str, key: str) -> Any:
        """Read data from storage."""
        pass

    @abstractmethod
    def list(self, bucket: str) -> List[str]:
        """List all keys in a bucket."""
        pass

    @abstractmethod
    def exists(self, bucket: str, key: str) -> bool:
        """Check if object exists."""
        pass

    @abstractmethod
    def delete(self, bucket: str, key: str) -> None:
        """Delete object from storage."""
        pass
