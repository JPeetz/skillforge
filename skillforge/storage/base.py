"""Base storage provider abstraction."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class StorageProvider(ABC):
    """Abstract base class for storage providers."""

    @abstractmethod
    def connect(self) -> None:
        """Connect to the storage backend."""
        pass

    @abstractmethod
    def disconnect(self) -> None:
        """Disconnect from the storage backend."""
        pass

    @abstractmethod
    def store(self, key: str, data: Dict[str, Any]) -> None:
        """Store data with a given key."""
        pass

    @abstractmethod
    def retrieve(self, key: str) -> Optional[Dict[str, Any]]:
        """Retrieve data by key."""
        pass

    @abstractmethod
    def list_keys(self, prefix: str = "") -> list[str]:
        """List all keys matching an optional prefix."""
        pass

    @abstractmethod
    def delete(self, key: str) -> None:
        """Delete data by key."""
        pass
