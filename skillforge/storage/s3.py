"""S3-compatible storage backend."""
from typing import List
from .base import StorageBackend

class S3Storage(StorageBackend):
    def __init__(self, bucket: str, region: str = "us-east-1", prefix: str = ""):
        self.bucket = bucket
        self.region = region
        self.prefix = prefix
    
    def write(self, path: str, content: str) -> None:
        raise NotImplementedError("S3 storage requires 'pip install skillforge[s3]'")
    
    def read(self, path: str) -> str:
        raise NotImplementedError("S3 storage requires 'pip install skillforge[s3]'")
    
    def list(self, prefix: str) -> List[str]:
        raise NotImplementedError("S3 storage requires 'pip install skillforge[s3]'")
    
    def delete(self, path: str) -> None:
        raise NotImplementedError("S3 storage requires 'pip install skillforge[s3]'")
    
    def exists(self, path: str) -> bool:
        raise NotImplementedError("S3 storage requires 'pip install skillforge[s3]'")
