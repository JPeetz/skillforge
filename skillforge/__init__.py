"""SkillForge: A framework for creating, evolving, reviewing, and publishing reusable AI skills."""

__version__ = "0.1.0"
__author__ = "SkillForge Team"

# Import main classes for easy access
from skillforge.storage.base import StorageProvider

__all__ = [
    "__version__",
    "__author__",
    "StorageProvider",
]
