"""Alibaba OSS storage backend."""
from typing import List
from .base import StorageBackend

class OSSStorage(StorageBackend):
    def __init__(self, endpoint: str, bucket: str, access_key: str, secret_key: str):
        self.endpoint = endpoint
        self.bucket = bucket
        self.access_key = access_key
        self.secret_key = secret_key
    
    def write(self, path: str, content: str) -> None:
        raise NotImplementedError("OSS storage requires 'pip install skillforge[oss]'")
    
    def read(self, path: str) -> str:
        raise NotImplementedError("OSS storage requires 'pip install skillforge[oss]'")
    
    def list(self, prefix: str) -> List[str]:
        raise NotImplementedError("OSS storage requires 'pip install skillforge[oss]'")
    
    def delete(self, path: str) -> None:
        raise NotImplementedError("OSS storage requires 'pip install skillforge[oss]'")
    
    def exists(self, path: str) -> bool:
        raise NotImplementedError("OSS storage requires 'pip install skillforge[oss]'")
