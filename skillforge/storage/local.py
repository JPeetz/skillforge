"""Local filesystem storage backend."""
import json
import logging
from pathlib import Path
from typing import List, Dict, Any
from .base import StorageBackend

logger = logging.getLogger(__name__)


class LocalStorage(StorageBackend):
    """Local filesystem storage using bucket/key pattern with JSON serialization."""

    def __init__(self, base_path: str):
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)

    def write(self, bucket: str, key: str, data: Dict[str, Any]) -> None:
        """Write data as JSON to {base_path}/{bucket}/{key}.json."""
        file_path = self.base_path / bucket / f"{key}.json"
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(json.dumps(data, indent=2))
        logger.debug("Wrote %s/%s", bucket, key)

    def read(self, bucket: str, key: str) -> Dict[str, Any]:
        """Read and deserialize JSON from {base_path}/{bucket}/{key}.json."""
        file_path = self.base_path / bucket / f"{key}.json"
        if not file_path.exists():
            raise FileNotFoundError(f"Object not found: {bucket}/{key}")
        return json.loads(file_path.read_text())

    def list(self, bucket: str) -> List[str]:
        """List keys in bucket, returning short names (without .json)."""
        bucket_path = self.base_path / bucket
        if not bucket_path.exists():
            return []
        return sorted([
            p.stem for p in bucket_path.iterdir()
            if p.is_file() and p.suffix == ".json"
        ])

    def delete(self, bucket: str, key: str) -> None:
        """Delete the object at {base_path}/{bucket}/{key}.json."""
        file_path = self.base_path / bucket / f"{key}.json"
        file_path.unlink(missing_ok=True)
        logger.debug("Deleted %s/%s", bucket, key)

    def exists(self, bucket: str, key: str) -> bool:
        """Check if object exists at {base_path}/{bucket}/{key}.json."""
        file_path = self.base_path / bucket / f"{key}.json"
        return file_path.exists()
