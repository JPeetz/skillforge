# skillforge/storage/local.py
import json
from pathlib import Path
from typing import Any, Dict, List, Optional
from .base import StorageBackend

class LocalStorage(StorageBackend):
    """Filesystem-based storage for sessions and skills."""

    def __init__(self, base_path: str):
        """Initialize with base directory."""
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)

    def _get_path(self, bucket: str, key: str) -> Path:
        """Construct file path for bucket/key."""
        bucket_path = self.base_path / bucket
        bucket_path.mkdir(parents=True, exist_ok=True)
        return bucket_path / f"{key}.json"

    def write(self, bucket: str, key: str, data: Any) -> None:
        """Write JSON data to file."""
        path = self._get_path(bucket, key)
        with open(path, "w") as f:
            json.dump(data, f, indent=2, default=str)

    def read(self, bucket: str, key: str) -> Any:
        """Read JSON data from file."""
        path = self._get_path(bucket, key)
        with open(path, "r") as f:
            return json.load(f)

    def list(self, bucket: str) -> List[str]:
        """List all keys in bucket (without .json extension)."""
        bucket_path = self.base_path / bucket
        if not bucket_path.exists():
            return []
        return [f.stem for f in bucket_path.glob("*.json")]

    def exists(self, bucket: str, key: str) -> bool:
        """Check if object exists."""
        return self._get_path(bucket, key).exists()

    def delete(self, bucket: str, key: str) -> None:
        """Delete object from storage."""
        path = self._get_path(bucket, key)
        if path.exists():
            path.unlink()
