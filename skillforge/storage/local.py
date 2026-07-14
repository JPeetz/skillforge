"""Local filesystem storage backend."""
from pathlib import Path
from typing import List
from .base import StorageBackend

class LocalStorage(StorageBackend):
    def __init__(self, base_path: str):
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)
    
    def write(self, path: str, content: str) -> None:
        file_path = self.base_path / path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content)
    
    def read(self, path: str) -> str:
        return (self.base_path / path).read_text()
    
    def list(self, prefix: str) -> List[str]:
        prefix_path = self.base_path / prefix
        if not prefix_path.exists():
            return []
        return sorted([str(p.relative_to(self.base_path)) for p in prefix_path.rglob("*") if p.is_file()])
    
    def delete(self, path: str) -> None:
        (self.base_path / path).unlink(missing_ok=True)
    
    def exists(self, path: str) -> bool:
        return (self.base_path / path).exists()
