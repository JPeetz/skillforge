"""Abstract storage backend interface."""
from abc import ABC, abstractmethod
from typing import List, Dict, Any


class StorageBackend(ABC):
    """Abstract storage backend using bucket/key pattern."""

    @abstractmethod
    def write(self, bucket: str, key: str, data: Dict[str, Any]) -> None:
        """Write data to bucket/key."""
        pass

    @abstractmethod
    def read(self, bucket: str, key: str) -> Dict[str, Any]:
        """Read data from bucket/key."""
        pass

    @abstractmethod
    def list(self, bucket: str) -> List[str]:
        """List keys in bucket (short names only)."""
        pass

    @abstractmethod
    def delete(self, bucket: str, key: str) -> None:
        """Delete object at bucket/key."""
        pass

    @abstractmethod
    def exists(self, bucket: str, key: str) -> bool:
        """Check if object exists at bucket/key."""
        pass
