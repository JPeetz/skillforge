"""S3-compatible storage backend using bucket/key pattern."""
import json
import logging
from typing import List, Dict, Any
from .base import StorageBackend

logger = logging.getLogger(__name__)

try:
    import boto3
    from botocore.exceptions import ClientError
    HAS_BOTO3 = True
except ImportError:
    HAS_BOTO3 = False


class S3Storage(StorageBackend):
    """S3-compatible storage using boto3."""

    def __init__(self, bucket: str, region: str = "us-east-1", prefix: str = ""):
        self._bucket = bucket
        self._region = region
        self._prefix = prefix.rstrip("/")

        if not HAS_BOTO3:
            raise ImportError(
                "S3 storage requires 'pip install skillforge[s3]' or 'pip install boto3'"
            )

        self._s3 = boto3.client("s3", region_name=region)

    def _make_key(self, key: str) -> str:
        """Build the full S3 key including prefix."""
        if self._prefix:
            return f"{self._prefix}/{key}.json"
        return f"{key}.json"

    def write(self, bucket: str, key: str, data: Dict[str, Any]) -> None:
        """Write data as JSON to S3."""
        s3_key = self._make_key(key)
        self._s3.put_object(
            Bucket=bucket or self._bucket,
            Key=s3_key,
            Body=json.dumps(data, indent=2),
            ContentType="application/json",
        )
        logger.debug("Wrote s3://%s/%s", bucket or self._bucket, s3_key)

    def read(self, bucket: str, key: str) -> Dict[str, Any]:
        """Read and deserialize JSON from S3."""
        s3_key = self._make_key(key)
        try:
            resp = self._s3.get_object(
                Bucket=bucket or self._bucket, Key=s3_key
            )
            return json.loads(resp["Body"].read().decode("utf-8"))
        except ClientError as e:
            if e.response["Error"]["Code"] == "NoSuchKey":
                raise FileNotFoundError(f"Object not found: {bucket}/{key}")
            raise

    def list(self, bucket: str) -> List[str]:
        """List keys in bucket, returning short names."""
        prefix = f"{self._prefix}/" if self._prefix else ""
        resp = self._s3.list_objects_v2(
            Bucket=bucket or self._bucket,
            Prefix=prefix,
            Delimiter="/",
        )

        keys = []
        for obj in resp.get("Contents", []):
            k = obj["Key"]
            # Strip prefix and .json extension
            if prefix and k.startswith(prefix):
                k = k[len(prefix):]
            if k.endswith(".json"):
                k = k[:-5]
            keys.append(k)
        return sorted(keys)

    def delete(self, bucket: str, key: str) -> None:
        """Delete object from S3."""
        s3_key = self._make_key(key)
        self._s3.delete_object(Bucket=bucket or self._bucket, Key=s3_key)
        logger.debug("Deleted s3://%s/%s", bucket or self._bucket, s3_key)

    def exists(self, bucket: str, key: str) -> bool:
        """Check if object exists in S3."""
        s3_key = self._make_key(key)
        try:
            self._s3.head_object(Bucket=bucket or self._bucket, Key=s3_key)
            return True
        except ClientError:
            return False
