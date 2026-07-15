"""Alibaba OSS storage backend using bucket/key pattern."""
import json
import logging
from typing import List, Dict, Any
from .base import StorageBackend

logger = logging.getLogger(__name__)

try:
    import oss2
    HAS_OSS2 = True
except ImportError:
    HAS_OSS2 = False


class OSSStorage(StorageBackend):
    """Alibaba OSS storage using oss2 SDK."""

    def __init__(self, endpoint: str, bucket: str,
                 access_key: str, secret_key: str):
        self._endpoint = endpoint
        self._bucket_name = bucket
        self._access_key = access_key
        self._secret_key = secret_key

        if not HAS_OSS2:
            raise ImportError(
                "OSS storage requires 'pip install skillforge[oss]' or 'pip install oss2'"
            )

        auth = oss2.Auth(access_key, secret_key)
        self._bucket = oss2.Bucket(auth, endpoint, bucket)

    def _make_key(self, key: str) -> str:
        """Build the full OSS key."""
        return f"{key}.json"

    def write(self, bucket: str, key: str, data: Dict[str, Any]) -> None:
        """Write data as JSON to OSS."""
        oss_key = self._make_key(key)
        self._bucket.put_object(oss_key, json.dumps(data, indent=2))
        logger.debug("Wrote oss://%s/%s", self._bucket_name, oss_key)

    def read(self, bucket: str, key: str) -> Dict[str, Any]:
        """Read and deserialize JSON from OSS."""
        oss_key = self._make_key(key)
        try:
            resp = self._bucket.get_object(oss_key)
            return json.loads(resp.read().decode("utf-8"))
        except oss2.exceptions.NoSuchKey:
            raise FileNotFoundError(f"Object not found: {bucket}/{key}")

    def list(self, bucket: str) -> List[str]:
        """List keys in bucket, returning short names."""
        keys = []
        for obj in oss2.ObjectIteratorV2(self._bucket, prefix="", delimiter=""):
            k = obj.key
            if k.endswith(".json"):
                k = k[:-5]
            keys.append(k)
        return sorted(keys)

    def delete(self, bucket: str, key: str) -> None:
        """Delete object from OSS."""
        oss_key = self._make_key(key)
        self._bucket.delete_object(oss_key)
        logger.debug("Deleted oss://%s/%s", self._bucket_name, oss_key)

    def exists(self, bucket: str, key: str) -> bool:
        """Check if object exists in OSS."""
        oss_key = self._make_key(key)
        return self._bucket.object_exists(oss_key)
