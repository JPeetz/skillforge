"""SkillForge: Unified skill lifecycle management platform."""
__version__ = "0.1.0"
__author__ = "AgentForge"

from .config import Config
from .capture.session_store import SessionStore
from .evolve.skill_manager import SkillManager

__all__ = ["Config", "SessionStore", "SkillManager", "__version__"]
